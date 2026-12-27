"""Stable contracts shared by the dispatcher and skills."""
from typing import Any, Protocol


class Skill(Protocol):
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Run a skill and return a JSON-compatible result."""
