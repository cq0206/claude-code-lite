from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict


@dataclass
class Tool:
    name: str
    description: str
    handler: Callable[..., str]


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def call(self, name: str, *args, **kwargs) -> str:
        if name not in self._tools:
            raise KeyError(f"tool not found: {name}")
        return self._tools[name].handler(*args, **kwargs)
