"""Minimal NVIDIA OpenAI-compatible chat-completions adapter.

The adapter returns proposed source text only. It never writes files, runs code,
creates branches, or promotes candidates. Keep NVIDIA_API_KEY server-side.
"""
from __future__ import annotations

import http.client
import json
import os
import re
import threading
import time
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from core.gap_detector import GAP_REASON, CapabilityGap, is_valid_capability


DEFAULT_BASE_URL = "https://integrate.api.nvidia.com/v1"
DEFAULT_MODEL = "nvidia/nemotron-3-nano-30b-a3b"
TARGET_SKILL_PATH = "skills/roman_to_int/skill.py"
MAX_RESPONSE_BYTES = 1_000_000
ALLOWED_CAPABILITIES = frozenset({"roman_to_int"})
_API_KEY = re.compile(r"[\x21-\x7e]{1,512}")
# Bounds threads left behind by requests that exceeded their total deadline.
_IN_FLIGHT = threading.BoundedSemaphore(4)


class _NoRedirect(HTTPRedirectHandler):
    """Never follow redirects: urllib would forward the Authorization header."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_open = build_opener(_NoRedirect).open


def _canonical_gap(gap: CapabilityGap) -> CapabilityGap:
    """Validate a gap strictly and rebuild it without any free-form content.

    This checks shape, not provenance: Python cannot prove who built an object.
    """
    if type(gap) is not CapabilityGap:
        raise TypeError("gap must be a CapabilityGap")
    name, evidence = gap.capability, gap.evidence
    valid = (
        is_valid_capability(name)
        and name in ALLOWED_CAPABILITIES
        and type(gap.reason) is str
        and gap.reason == GAP_REASON
        and type(evidence) is dict
        and all(type(key) is str for key in evidence)
        and {"status", "skill"} <= set(evidence) <= {"status", "skill", "original_request"}
        and type(evidence["status"]) is str
        and evidence["status"] == "capability_missing"
        and type(evidence["skill"]) is str
        and evidence["skill"] == name
    )
    if valid and "original_request" in evidence:
        request = evidence["original_request"]
        valid = type(request) is dict and set(request) <= {"text"} and all(
            type(value) is str and len(value) <= 256 for value in request.values()
        )
    if not valid:
        raise ValueError("Invalid or unauthorized capability gap.")
    return CapabilityGap(name, GAP_REASON, {"status": "capability_missing", "skill": name})


def _fetch(request: Request, timeout: float, total_timeout: float) -> bytes:
    """Return the body, or raise TimeoutError after total_timeout seconds."""
    if not _IN_FLIGHT.acquire(blocking=False):
        raise NemotronRequestError("Too many NVIDIA requests are still pending.")
    deadline = time.monotonic() + total_timeout
    outcome: list = []

    def work() -> None:
        try:
            body = bytearray()
            with _open(request, timeout=timeout) as response:
                while len(body) <= MAX_RESPONSE_BYTES:
                    if time.monotonic() > deadline:
                        raise TimeoutError
                    chunk = response.read1(65536)
                    if not chunk:
                        break
                    body += chunk
            outcome.append(bytes(body))
        except BaseException as exc:  # handed to the calling thread
            outcome.append(exc)
        finally:
            _IN_FLIGHT.release()

    worker = threading.Thread(target=work, daemon=True)
    try:
        worker.start()
    except RuntimeError:
        _IN_FLIGHT.release()
        raise
    worker.join(total_timeout)
    if worker.is_alive() or not outcome:
        raise TimeoutError
    if isinstance(outcome[0], BaseException):
        raise outcome[0]
    return outcome[0]


class NemotronConfigurationError(RuntimeError):
    pass


class NemotronRequestError(RuntimeError):
    pass


class NemotronAdapter:
    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
        timeout: float = 45.0,
        total_timeout: float = 60.0,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.getenv("NVIDIA_API_KEY")
        self.model = model or os.getenv("NVIDIA_MODEL", DEFAULT_MODEL)
        self.base_url = (base_url or os.getenv("NVIDIA_BASE_URL", DEFAULT_BASE_URL)).rstrip("/")
        self.timeout = timeout
        self.total_timeout = total_timeout

    @property
    def configured(self) -> bool:
        return bool(self.api_key and self.model and self.base_url)

    def generate_skill_candidate(self, gap: CapabilityGap, max_tokens: int = 1200) -> str:
        """Ask Nemotron for one candidate file; return text without executing it."""
        safe_gap = _canonical_gap(gap)
        if not self.configured:
            raise NemotronConfigurationError(
                "NVIDIA is not configured; set NVIDIA_API_KEY (and optionally NVIDIA_MODEL/NVIDIA_BASE_URL)."
            )
        if self.base_url != DEFAULT_BASE_URL:
            raise NemotronConfigurationError("Only the official NVIDIA endpoint is allowed.")
        if not _API_KEY.fullmatch(self.api_key):
            # http.client would otherwise echo the key in its error message.
            raise NemotronConfigurationError("NVIDIA_API_KEY has an invalid format.")
        if max_tokens < 1 or max_tokens > 4000:
            raise ValueError("max_tokens must be between 1 and 4000")

        prompt = (
            "Generate exactly one Python source file for this missing skill. "
            f"The only permitted target path is {TARGET_SKILL_PATH}. "
            "Return only Python source code, with no Markdown fences or explanation. "
            "Do not create tests, other files, imports of third-party packages, "
            "filesystem/network access, subprocesses, or dynamic code execution. "
            "The host will review and test this candidate in isolation; do not claim "
            "that it has been executed or approved.\n\n"
            "Task specification:\n"
            '- run({"text": "XIV"}) returns {"ok": true, "value": 14}.\n'
            "- Accept only canonical uppercase Roman numerals representing integers 1..3999.\n"
            '- Invalid input returns {"ok": false, "error": "invalid_roman"}.\n'
            "- One file, standard library only.\n\n"
            "Detected capability gap:\n"
            + json.dumps(safe_gap.to_dict(), ensure_ascii=False, sort_keys=True)
        )
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You generate narrowly scoped Python skill candidates."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.1,
            "max_tokens": max_tokens,
        }
        request = Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            body = _fetch(request, self.timeout, self.total_timeout)
            if len(body) > MAX_RESPONSE_BYTES:
                raise NemotronRequestError("NVIDIA response exceeded the size limit.")
            result = json.loads(body.decode("utf-8"))
        except HTTPError as exc:
            raise NemotronRequestError(f"NVIDIA request failed with HTTP {exc.code}.") from None
        except (URLError, TimeoutError, OSError, http.client.HTTPException):
            raise NemotronRequestError("Could not reach the NVIDIA inference endpoint.") from None
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise NemotronRequestError("NVIDIA returned an invalid JSON response.") from None

        try:
            choice = result["choices"][0]
            finish_reason = choice.get("finish_reason")
            content = choice["message"]["content"]
        except (KeyError, IndexError, TypeError, AttributeError):
            raise NemotronRequestError("NVIDIA response did not contain a chat completion.") from None
        if finish_reason == "length":
            raise NemotronRequestError("NVIDIA truncated the candidate (finish_reason=length).")
        if not isinstance(content, str) or not content.strip():
            raise NemotronRequestError("NVIDIA returned an empty candidate.")

        candidate = content.strip()
        candidate = re.sub(r"^\x60{3}(?:python)?\s*\n", "", candidate)
        candidate = re.sub(r"\n\x60{3}$", "", candidate)
        return candidate.strip()
