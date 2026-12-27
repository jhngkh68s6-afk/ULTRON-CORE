"""Minimal dispatcher; unknown capabilities are reported as gaps."""
from typing import Any
from core.registry import SkillRegistry


class Dispatcher:
    def __init__(self, registry: SkillRegistry) -> None:
        self.registry = registry

    def dispatch(self, skill_name: str, payload: dict[str, Any]) -> dict[str, Any]:
        runner = self.registry.get(skill_name)
        if runner is None:
            return {
                "ok": False,
                "status": "capability_missing",
                "skill": skill_name,
            }
        result = runner(payload)
        if not isinstance(result, dict):
            raise TypeError("Skills must return a dictionary")
        return {"ok": True, "status": "completed", "skill": skill_name, "result": result}
