"""Vera Bishop — shared domain contracts.

This module defines WHAT data means. It does not implement cognition,
memory storage, personality, perception, hardware access, or action.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional, Tuple

SCHEMA_VERSION = 1


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Modality(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    SENSOR = "sensor"
    TOUCH = "touch"
    LOCATION = "location"
    ENVIRONMENT = "environment"


class SignalKind(str, Enum):
    INPUT = "input"
    OUTPUT = "output"
    STATE = "state"
    EVENT = "event"


class MemoryKind(str, Enum):
    WORKING = "working"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    PROCEDURAL = "procedural"
    SELF = "self"
    ASSOCIATIVE = "associative"


class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class Timestamp:
    value: datetime = field(default_factory=utc_now)

    def __post_init__(self) -> None:
        if self.value.tzinfo is None or self.value.utcoffset() is None:
            raise ValueError("Timestamp must be timezone-aware.")

    def iso(self) -> str:
        return self.value.astimezone(timezone.utc).isoformat()


@dataclass(frozen=True)
class Confidence:
    value: float
    source: str = "unknown"

    def __post_init__(self) -> None:
        if not 0.0 <= self.value <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")


@dataclass(frozen=True)
class SensorReading:
    sensor_id: str
    modality: Modality
    value: Any
    unit: Optional[str] = None
    timestamp: Timestamp = field(default_factory=Timestamp)
    confidence: Confidence = field(default_factory=lambda: Confidence(1.0, "device"))
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class InputSignal:
    signal_id: str
    modality: Modality
    kind: SignalKind
    payload: Any
    timestamp: Timestamp = field(default_factory=Timestamp)
    priority: Priority = Priority.NORMAL
    confidence: Confidence = field(default_factory=lambda: Confidence(1.0, "system"))
    source: str = "unknown"
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class CognitiveBudget:
    max_active_items: int = 7
    max_parallel_tasks: int = 4
    max_context_tokens: int = 4096
    max_sensor_events_per_cycle: int = 32
    max_reasoning_depth: int = 8

    def __post_init__(self) -> None:
        for name, value in self.__dict__.items():
            if value <= 0:
                raise ValueError(f"{name} must be positive.")


@dataclass(frozen=True)
class CognitiveState:
    attention_items: Tuple[str, ...] = ()
    active_tasks: Tuple[str, ...] = ()
    workload: float = 0.0
    budget: CognitiveBudget = field(default_factory=CognitiveBudget)

    def __post_init__(self) -> None:
        if not 0.0 <= self.workload <= 1.0:
            raise ValueError("workload must be between 0.0 and 1.0.")
        if len(self.attention_items) > self.budget.max_active_items:
            raise ValueError("attention_items exceeds active-item budget.")
        if len(self.active_tasks) > self.budget.max_parallel_tasks:
            raise ValueError("active_tasks exceeds parallel-task budget.")


@dataclass(frozen=True)
class MemoryReference:
    memory_id: str
    kind: MemoryKind
    relevance: float = 0.0
    confidence: float = 1.0

    def __post_init__(self) -> None:
        if not 0.0 <= self.relevance <= 1.0:
            raise ValueError("relevance must be between 0.0 and 1.0.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0.")


@dataclass(frozen=True)
class ThoughtCandidate:
    thought_id: str
    content: str
    source_signals: Tuple[str, ...] = ()
    memory_refs: Tuple[MemoryReference, ...] = ()
    priority: Priority = Priority.NORMAL
    confidence: Confidence = field(default_factory=lambda: Confidence(0.5, "inference"))
    created_at: Timestamp = field(default_factory=Timestamp)

    def __post_init__(self) -> None:
        if not self.content.strip():
            raise ValueError("ThoughtCandidate.content cannot be empty.")


@dataclass(frozen=True)
class ActionRequest:
    action_id: str
    name: str
    arguments: Mapping[str, Any] = field(default_factory=dict)
    priority: Priority = Priority.NORMAL
    requires_confirmation: bool = True


@dataclass(frozen=True)
class SafetyDecision:
    allowed: bool
    reason: str
    priority: Priority = Priority.NORMAL


@dataclass(frozen=True)
class EventEnvelope:
    event_id: str
    kind: str
    payload: Any
    timestamp: Timestamp = field(default_factory=Timestamp)
    source: str = "unknown"
    schema_version: int = SCHEMA_VERSION
    correlation_id: Optional[str] = None
