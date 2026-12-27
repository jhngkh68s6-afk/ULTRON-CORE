from core.dispatcher import Dispatcher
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
