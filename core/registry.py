"""Explicit registry of approved, built-in skills.

Candidate code is never imported dynamically by this registry.
"""
from typing import Any, Callable

SkillRunner = Callable[[dict[str, Any]], dict[str, Any]]


class SkillRegistry:
    def __init__(self) -> None:
        self._skills: dict[str, SkillRunner] = {}

    def register(self, name: str, runner: SkillRunner) -> None:
        if not name or name in self._skills:
            raise ValueError("Skill name must be non-empty and unique")
        self._skills[name] = runner

    def get(self, name: str) -> SkillRunner | None:
        return self._skills.get(name)

    def names(self) -> tuple[str, ...]:
        return tuple(sorted(self._skills))
