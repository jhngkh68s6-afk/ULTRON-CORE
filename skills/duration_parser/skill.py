"""Parse a deliberately small, deterministic Spanish duration vocabulary."""
import re
from typing import Any

_UNITS = {
    "segundo": 1, "segundos": 1,
    "minuto": 60, "minutos": 60,
    "hora": 3600, "horas": 3600,
}


def run(payload: dict[str, Any]) -> dict[str, Any]:
    text = payload.get("text")
    if not isinstance(text, str) or not text.strip():
        return {"ok": False, "error": "text_required"}

    normalized = text.lower().strip()
    match = re.fullmatch(r"(\d+)\s+(segundos?|minutos?|horas?)", normalized)
    if not match:
        return {"ok": False, "error": "unsupported_duration"}

    try:
        amount = int(match.group(1))
    except ValueError:
        # Python limits decimal-string conversion length; malformed/huge values
        # are ordinary unsupported input, not an exception for callers.
        return {"ok": False, "error": "unsupported_duration"}

    unit = match.group(2)
    return {"ok": True, "seconds": amount * _UNITS[unit]}
