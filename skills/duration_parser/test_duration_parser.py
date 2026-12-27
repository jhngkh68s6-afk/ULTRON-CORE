from skills.duration_parser.skill import run


def test_minutes_to_seconds():
    assert run({"text": "2 minutos"}) == {"ok": True, "seconds": 120}


def test_hours_to_seconds():
    assert run({"text": "1 hora"}) == {"ok": True, "seconds": 3600}


def test_rejects_unsupported_phrase():
    assert run({"text": "tres cuartos de hora"}) == {
        "ok": False,
        "error": "unsupported_duration",
    }


def test_rejects_missing_text():
    assert run({}) == {"ok": False, "error": "text_required"}


def test_rejects_extremely_large_integer_without_raising():
    huge_number = "9" * 10_000
    assert run({"text": f"{huge_number} segundos"}) == {
        "ok": False,
        "error": "unsupported_duration",
    }
