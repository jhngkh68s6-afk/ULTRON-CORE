from core.gap_detector import detect_capability_gap


def test_detects_dispatcher_skill_field_and_allowlisted_request():
    request = {
        "text": "Convert XIV",
        "password": "do-not-retain",
        "email": "private@example.com",
    }
    gap = detect_capability_gap(
        {"status": "capability_missing", "skill": "roman_to_int"},
        request,
    )

    assert gap is not None
    assert gap.capability == "roman_to_int"
    assert gap.evidence["status"] == "capability_missing"
    assert gap.evidence["original_request"] == {"text": "Convert XIV"}


def test_ignores_success():
    assert detect_capability_gap({"status": "completed", "skill": "roman_to_int"}) is None


def test_handles_missing_skill_name():
    gap = detect_capability_gap({"status": "capability_missing"})
    assert gap is not None
    assert gap.capability == "unspecified"
