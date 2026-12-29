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


def test_dispatcher_gap_detector_integration_keeps_only_allowlisted_text():
    request = {
        "text": "XIV",
        "password": "hidden-password",
        "clave": "hidden-clave",
        "pwd": "hidden-pwd",
        "correo": "person@example.com",
        "telefono": "+34123456789",
        "arbitrary_metadata": "must-not-be-kept",
    }
    dispatch_result = Dispatcher(SkillRegistry()).dispatch("roman_to_int", request)

    gap = detect_capability_gap(dispatch_result, request)

    assert gap is not None
    assert gap.capability == "roman_to_int"
    assert gap.evidence["original_request"] == {"text": "XIV"}


def test_redacts_common_token_shapes_inside_allowlisted_text():
    request = {
        "text": (
            "ghp_abcdefghijklmnopqrstuvwxyz123456 "
            "github_pat_abcdefghijklmnopqrstuvwxyz123456 "
            "Bearer abcdefghijklmnopqrstuvwxyz"
        )
    }
    gap = detect_capability_gap(
        {"status": "capability_missing", "skill": "roman_to_int"},
        request,
    )
    safe_text = gap.evidence["original_request"]["text"]

    assert "ghp_abcdefghijklmnopqrstuvwxyz123456" not in safe_text
    assert "github_pat_abcdefghijklmnopqrstuvwxyz123456" not in safe_text
    assert "Bearer abcdefghijklmnopqrstuvwxyz" not in safe_text
    assert safe_text.count("[redacted-token]") == 2
    assert "Bearer [redacted]" in safe_text


def test_non_string_text_is_not_preserved():
    gap = detect_capability_gap(
        {"status": "capability_missing", "skill": "roman_to_int"},
        {"text": 123, "password": "hidden"},
    )
    assert gap.evidence["original_request"] == {}


def test_redacts_nvapi_token_and_email_inside_allowlisted_text():
    request = {
        "text": "contact person@example.com; token nvapi-abcdefghijklmnopqrstuvwxyz123456"
    }
    gap = detect_capability_gap(
        {"status": "capability_missing", "skill": "roman_to_int"},
        request,
    )
    safe_text = gap.evidence["original_request"]["text"]

    assert "person@example.com" not in safe_text
    assert "nvapi-abcdefghijklmnopqrstuvwxyz123456" not in safe_text
    assert "[redacted-email]" in safe_text
    assert "[redacted-token]" in safe_text
