"""Turn dispatcher misses into explicit, reviewable capability gaps."""
from dataclasses import dataclass
import re
from typing import Any, Mapping


_SENSITIVE_KEY = re.compile(
    r"(password|passwd|secret|token|api[_-]?key|authorization|credential|"
    r"cookie|session|email|phone|address|private[_-]?key)",
    re.IGNORECASE,
)
_EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
_BEARER = re.compile(r"(?i)\bBearer\s+\S+")
_LONG_SECRET = re.compile(r"\b(?:sk|ghp|github_pat|nvapi)-[A-Za-z0-9_-]{8,}\b")


def _safe_value(value: Any, depth: int = 0) -> Any:
    """Keep useful request context while excluding common sensitive fields."""
    if depth > 4:
        return "[truncated]"
    if value is None or isinstance(value, (bool, int, float)):
        return value
    if isinstance(value, str):
        safe = _EMAIL.sub("[redacted-email]", value)
        safe = _BEARER.sub("Bearer [redacted]", safe)
        safe = _LONG_SECRET.sub("[redacted-secret]", safe)
        return safe[:256]
    if isinstance(value, Mapping):
        safe_items: dict[str, Any] = {}
        for key, item in value.items():
            if not isinstance(key, str) or _SENSITIVE_KEY.search(key):
                continue
            safe_items[key[:80]] = _safe_value(item, depth + 1)
        return safe_items
    if isinstance(value, (list, tuple)):
        return [_safe_value(item, depth + 1) for item in value[:20]]
    return "[unsupported]"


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
    """Detect a dispatcher miss, preserving a sanitized copy of its request."""
    if dispatch_result.get("status") != "capability_missing":
        return None

    # Dispatcher contract calls this field "skill" (not "capability").
    capability = dispatch_result.get("skill")
    if not isinstance(capability, str) or not capability.strip():
        capability = dispatch_result.get("capability")
    if not isinstance(capability, str) or not capability.strip():
        capability = "unspecified"

    evidence: dict[str, Any] = {
        "status": "capability_missing",
        "skill": capability,
    }
    if original_request is not None:
        evidence["original_request"] = _safe_value(original_request)

    return CapabilityGap(
        capability=capability,
        reason="No approved skill is registered for this capability.",
        evidence=evidence,
    )
