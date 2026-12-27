from core.dispatcher import Dispatcher
from core.gap_detector import detect_capability_gap
from core.registry import SkillRegistry


def test_dispatches_registered_skill():
    registry = SkillRegistry()
    registry.register("echo", lambda payload: {"value": payload["value"]})
    result = Dispatcher(registry).dispatch("echo", {"value": "hello"})
    assert result == {
        "ok": True,
        "status": "completed",
        "skill": "echo",
        "result": {"value": "hello"},
    }


def test_reports_missing_capability():
    result = Dispatcher(SkillRegistry()).dispatch("unknown", {})
    assert result == {
        "ok": False,
        "status": "capability_missing",
        "skill": "unknown",
    }


def test_dispatcher_gap_detector_integration_preserves_skill_and_safe_request():
    request = {"text": "XIV", "api_key": "do-not-store", "note": "contact me at a@example.com"}
    dispatch_result = Dispatcher(SkillRegistry()).dispatch("roman_to_int", request)

    gap = detect_capability_gap(dispatch_result, request)

    assert gap is not None
    assert gap.capability == "roman_to_int"
    assert gap.evidence["skill"] == "roman_to_int"
    assert gap.evidence["original_request"]["text"] == "XIV"
    assert "api_key" not in gap.evidence["original_request"]
    assert "[redacted-email]" in gap.evidence["original_request"]["note"]
    assert "do-not-store" not in str(gap.evidence)
