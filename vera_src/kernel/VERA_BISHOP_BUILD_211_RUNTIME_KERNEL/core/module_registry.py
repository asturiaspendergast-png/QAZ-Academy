"""Vera module registry and architecture-integrity checks."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any


class ModuleStatus(str, Enum):
    PLANNED = "planned"
    DESIGNED = "designed"
    IMPLEMENTED = "implemented"
    TESTED = "tested"
    INTEGRATED = "integrated"
    STABLE = "stable"
    EXPERIMENTAL = "experimental"
    DEPRECATED = "deprecated"
    REPLACED = "replaced"
    BLOCKED = "blocked"
    DEFERRED = "deferred"


@dataclass
class ModuleDefinition:
    module_id: str
    name: str
    layer: str
    status: ModuleStatus = ModuleStatus.PLANNED
    version: str = "0.1.0"
    dependencies: list[str] = field(default_factory=list)
    responsibilities: list[str] = field(default_factory=list)
    non_responsibilities: list[str] = field(default_factory=list)
    reads_state: list[str] = field(default_factory=list)
    writes_state: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["status"] = self.status.value
        return data


class ModuleRegistry:
    """Explicit registry; registration never silently overwrites a module."""

    def __init__(self) -> None:
        self._modules: dict[str, ModuleDefinition] = {}

    def register(self, module: ModuleDefinition) -> None:
        if not module.module_id.strip() or not module.name.strip():
            raise ValueError("module_id and name are required")
        if module.module_id in module.dependencies:
            raise ValueError("a module cannot depend on itself")
        if module.module_id in self._modules:
            raise ValueError(f"module already registered: {module.module_id}")
        self._modules[module.module_id] = module

    def get(self, module_id: str) -> ModuleDefinition:
        try:
            return self._modules[module_id]
        except KeyError:
            raise KeyError(f"unknown module: {module_id}") from None

    def all(self) -> tuple[ModuleDefinition, ...]:
        return tuple(self._modules[key] for key in sorted(self._modules))

    def validate(self) -> list[str]:
        errors: list[str] = []
        writers: dict[str, list[str]] = {}
        for module in self._modules.values():
            for dep in module.dependencies:
                if dep not in self._modules:
                    errors.append(f"{module.module_id}: missing dependency {dep}")
            for state in module.writes_state:
                writers.setdefault(state, []).append(module.module_id)
        for state, ids in writers.items():
            if len(set(ids)) > 1:
                errors.append(f"state ownership conflict: {state} <- {sorted(set(ids))}")
        errors.extend(self._cycles())
        return errors

    def _cycles(self) -> list[str]:
        errors: list[str] = []
        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(node: str, path: list[str]) -> None:
            if node in visiting:
                start = path.index(node) if node in path else 0
                errors.append("dependency cycle: " + " -> ".join(path[start:] + [node]))
                return
            if node in visited:
                return
            visiting.add(node)
            for dep in self._modules[node].dependencies:
                if dep in self._modules:
                    visit(dep, path + [node])
            visiting.remove(node)
            visited.add(node)

        for module_id in self._modules:
            visit(module_id, [])
        return errors
