"""Vera Bishop — centralized bounded cognitive state.

State only: no reasoning, perception, memory retrieval, personality logic,
or hardware control. Higher layers consume and update this state through
explicit interfaces.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import time
import uuid
from typing import Any, Optional


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, float(value)))


class ProcessingPhase(str, Enum):
    IDLE = "idle"
    PERCEIVING = "perceiving"
    ATTENDING = "attending"
    THINKING = "thinking"
    REASONING = "reasoning"
    DECIDING = "deciding"
    ACTING = "acting"
    LEARNING = "learning"
    RECOVERING = "recovering"


class CognitiveLoadLevel(str, Enum):
    NORMAL = "normal"
    ELEVATED = "elevated"
    HIGH = "high"
    SATURATED = "saturated"
    THROTTLED = "throttled"


@dataclass
class Percept:
    source: str
    modality: str
    data: Any
    confidence: float = 1.0
    salience: float = 0.5
    timestamp: float = field(default_factory=time.time)
    percept_id: str = field(default_factory=lambda: uuid.uuid4().hex)

    def __post_init__(self) -> None:
        self.confidence = _clamp(self.confidence)
        self.salience = _clamp(self.salience)


@dataclass
class AttentionTarget:
    label: str
    priority: float = 0.5
    source_id: Optional[str] = None
    timestamp: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        self.priority = _clamp(self.priority)


@dataclass
class CognitiveGoal:
    description: str
    priority: float = 0.5
    progress: float = 0.0
    active: bool = True

    def __post_init__(self) -> None:
        self.priority = _clamp(self.priority)
        self.progress = _clamp(self.progress)


@dataclass
class CognitiveLoad:
    perceptual: float = 0.0
    attentional: float = 0.0
    working_memory: float = 0.0
    reasoning: float = 0.0
    planning: float = 0.0
    level: CognitiveLoadLevel = CognitiveLoadLevel.NORMAL

    def total(self) -> float:
        value = (
            self.perceptual * 0.15
            + self.attentional * 0.20
            + self.working_memory * 0.25
            + self.reasoning * 0.25
            + self.planning * 0.15
        )
        return _clamp(value)

    def update_level(self) -> CognitiveLoadLevel:
        score = self.total()
        if score < 0.25:
            self.level = CognitiveLoadLevel.NORMAL
        elif score < 0.50:
            self.level = CognitiveLoadLevel.ELEVATED
        elif score < 0.75:
            self.level = CognitiveLoadLevel.HIGH
        elif score < 0.90:
            self.level = CognitiveLoadLevel.SATURATED
        else:
            self.level = CognitiveLoadLevel.THROTTLED
        return self.level


@dataclass
class HardwareSnapshot:
    cpu_usage: Optional[float] = None
    memory_usage: Optional[float] = None
    gpu_usage: Optional[float] = None
    temperature_c: Optional[float] = None
    battery_percent: Optional[float] = None
    thermal_warning: bool = False
    resource_warning: bool = False
    timestamp: float = field(default_factory=time.time)

    def normalize(self) -> None:
        for field_name in (
            "cpu_usage", "memory_usage", "gpu_usage", "battery_percent"
        ):
            value = getattr(self, field_name)
            if value is not None:
                setattr(self, field_name, _clamp(value))
        self.timestamp = time.time()


class CognitiveState:
    """Bounded, serializable current-state surface for cognition."""

    def __init__(
        self,
        percept_capacity: int = 16,
        attention_capacity: int = 7,
        goal_capacity: int = 8,
    ) -> None:
        if percept_capacity < 1 or attention_capacity < 1 or goal_capacity < 1:
            raise ValueError("State capacities must be positive.")
        self.percept_capacity = int(percept_capacity)
        self.attention_capacity = int(attention_capacity)
        self.goal_capacity = int(goal_capacity)
        self.created_at = time.time()
        self.updated_at = self.created_at
        self.phase = ProcessingPhase.IDLE
        self.current_input: Optional[str] = None
        self.percepts: list[Percept] = []
        self.attention: list[AttentionTarget] = []
        self.goals: list[CognitiveGoal] = []
        self.cognitive_load = CognitiveLoad()
        self.hardware = HardwareSnapshot()
        self.current_thought_id: Optional[str] = None
        self.current_decision_id: Optional[str] = None
        self.confidence = 0.0
        self.uncertainty = 1.0
        self.cycle_count = 0
        self.metadata: dict[str, Any] = {}

    def touch(self) -> None:
        self.updated_at = time.time()

    def begin_cycle(self, user_input: Optional[str] = None) -> None:
        self.cycle_count += 1
        self.current_input = user_input
        self.phase = ProcessingPhase.PERCEIVING
        self.touch()

    def set_phase(self, phase: ProcessingPhase) -> None:
        self.phase = ProcessingPhase(phase)
        self.touch()

    def add_percept(self, percept: Percept) -> None:
        self.percepts.append(percept)
        self.percepts = self.percepts[-self.percept_capacity:]
        self.touch()

    def focus(self, label: str, priority: float = 0.5, source_id: Optional[str] = None) -> None:
        self.attention = [x for x in self.attention if x.label != label]
        self.attention.append(AttentionTarget(label, priority, source_id))
        self.attention.sort(key=lambda x: x.priority, reverse=True)
        self.attention = self.attention[: self.attention_capacity]
        self.touch()

    def add_goal(self, description: str, priority: float = 0.5) -> CognitiveGoal:
        goal = CognitiveGoal(description, priority)
        self.goals.append(goal)
        self.goals.sort(key=lambda x: x.priority, reverse=True)
        self.goals = self.goals[: self.goal_capacity]
        self.touch()
        return goal

    def set_confidence(self, confidence: float) -> None:
        self.confidence = _clamp(confidence)
        self.uncertainty = 1.0 - self.confidence
        self.touch()

    def update_load(self, **values: float) -> CognitiveLoadLevel:
        for name in ("perceptual", "attentional", "working_memory", "reasoning", "planning"):
            if name in values:
                setattr(self.cognitive_load, name, _clamp(values[name]))
        level = self.cognitive_load.update_level()
        self.touch()
        return level

    def update_hardware(self, **values: Any) -> None:
        for key, value in values.items():
            if not hasattr(self.hardware, key):
                raise AttributeError(f"Unknown hardware state field: {key}")
            setattr(self.hardware, key, value)
        self.hardware.normalize()
        self.touch()

    def snapshot(self) -> dict[str, Any]:
        return {
            "phase": self.phase.value,
            "cycle_count": self.cycle_count,
            "current_input": self.current_input,
            "attention": [x.label for x in self.attention],
            "goals": [x.description for x in self.goals if x.active],
            "current_thought_id": self.current_thought_id,
            "current_decision_id": self.current_decision_id,
            "confidence": self.confidence,
            "uncertainty": self.uncertainty,
            "cognitive_load": {
                "total": self.cognitive_load.total(),
                "level": self.cognitive_load.level.value,
            },
            "hardware": {
                "cpu_usage": self.hardware.cpu_usage,
                "memory_usage": self.hardware.memory_usage,
                "gpu_usage": self.hardware.gpu_usage,
                "temperature_c": self.hardware.temperature_c,
            },
        }


__all__ = [
    "ProcessingPhase",
    "CognitiveLoadLevel",
    "Percept",
    "AttentionTarget",
    "CognitiveGoal",
    "CognitiveLoad",
    "HardwareSnapshot",
    "CognitiveState",
]
