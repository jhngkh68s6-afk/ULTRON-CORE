"""Turn dispatcher misses into explicit, reviewable capability gaps.

Request evidence is intentionally allowlisted for the Roman-numeral demo.
Text redaction catches common patterns but cannot guarantee detection of every
secret embedded in arbitrary free text.
"""
from dataclasses import dataclass
import re
from typing import Any, Mapping


GAP_REASON = "No approved skill is registered for this capability."
_CAPABILITY = re.compile(r"[a-z][a-z0-9_]{0,63}")


def is_valid_capability(name: object) -> bool:
    return type(name) is str and _CAPABILITY.fullmatch(name) is not None


_EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
_BEARER = re.compile(r"(?i)\bBearer\s+\S+")
_TOKEN_LIKE = re.compile(
    r"\b(?:ghp|github_pat|sk|nvapi)[_-][A-Za-z0-9_-]{8,}\b",
    re.IGNORECASE,
)


def _sanitize_text(value: str) -> str:
    """Redact common recognizable patterns; this is not secret detection."""
    safe = _EMAIL.sub("[redacted-email]", value)
    safe = _BEARER.sub("Bearer [redacted]", safe)
    safe = _TOKEN_LIKE.sub("[redacted-token]", safe)
    return safe[:256]


def _safe_request(original_request: Mapping[str, Any]) -> dict[str, str]:
    """For this demo, retain only the string-valued 'text' input field."""
    text = original_request.get("text")
    if not isinstance(text, str):
        return {}
    return {"text": _sanitize_text(text)}


@dataclass(frozen=True)
class CapabilityGap:
    capability: str
    reason: str
    evidence: Mapping[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return {
            "capability": self.capability,
            "reason": self.reason,
            "evidence": dict(self.evidence),
        }


def detect_capability_gap(
    dispatch_result: Mapping[str, Any],
    original_request: Mapping[str, Any] | None = None,
) -> CapabilityGap | None:
    """Detect a dispatcher miss, preserving only allowlisted request evidence."""
    if dispatch_result.get("status") != "capability_missing":
        return None

    # Dispatcher contract calls this field "skill" (not "capability").
    capability = dispatch_result.get("skill")
    if not isinstance(capability, str) or not capability.strip():
        capability = dispatch_result.get("capability")
    if not is_valid_capability(capability):
        capability = "unspecified"

    evidence: dict[str, Any] = {
        "status": "capability_missing",
        "skill": capability,
    }
    if original_request is not None:
        evidence["original_request"] = _safe_request(original_request)

    return CapabilityGap(
        capability=capability,
        reason=GAP_REASON,
        evidence=evidence,
    )
