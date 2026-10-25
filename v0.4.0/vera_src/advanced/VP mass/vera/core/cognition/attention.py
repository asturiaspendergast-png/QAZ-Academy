"""Bounded, explainable attention selection for Vera."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
import time
from typing import Any, Iterable


class AttentionKind(str, Enum):
    INFORMATION = "information"
    TASK = "task"
    WARNING = "warning"
    QUESTION = "question"
    SOCIAL = "social"
    SENSOR = "sensor"
    MEMORY = "memory"
    THOUGHT = "thought"
    NOVELTY = "novelty"
    SYSTEM = "system"


@dataclass
class AttentionCandidate:
    key: str
    relevance: float = 0.5
    salience: float = 0.5
    novelty: float = 0.0
    urgency: float = 0.0
    persistence: float = 0.0
    importance: float = 0.5
    kind: AttentionKind = AttentionKind.INFORMATION
    source: str = "unknown"
    created_at: float = field(default_factory=time.time)
    last_seen_at: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        for name in ("relevance", "salience", "novelty", "urgency", "persistence", "importance"):
            setattr(self, name, max(0.0, min(1.0, float(getattr(self, name)))))

    def refresh(self) -> None:
        self.last_seen_at = time.time()
        self.persistence = min(1.0, self.persistence + 0.12)
        self.novelty *= 0.85

    def score(self, decay_seconds: float = 30.0) -> float:
        age = max(0.0, time.time() - self.last_seen_at)
        decay = math.exp(-age / decay_seconds)
        value = (
            0.20 * self.relevance
            + 0.20 * self.salience
            + 0.15 * self.novelty
            + 0.25 * self.urgency
            + 0.15 * self.persistence
            + 0.05 * self.importance
        ) * decay
        return max(0.0, min(1.0, value))


class AttentionController:
    """Selects a bounded set of attention targets without performing reasoning."""

    def __init__(self, capacity: int = 3, decay_seconds: float = 30.0) -> None:
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        if decay_seconds <= 0:
            raise ValueError("decay_seconds must be > 0")
        self.capacity = int(capacity)
        self.decay_seconds = float(decay_seconds)
        self.current: tuple[AttentionCandidate, ...] = ()
        self.task: str | None = None

    def submit(self, candidate: AttentionCandidate) -> AttentionCandidate:
        return candidate

    def set_task(self, task: str | None) -> None:
        self.task = task.strip() if task else None

    def select(self, candidates: Iterable[AttentionCandidate]) -> tuple[AttentionCandidate, ...]:
        unique: dict[str, AttentionCandidate] = {}
        for candidate in candidates:
            if candidate.key in unique:
                unique[candidate.key].refresh()
            else:
                unique[candidate.key] = candidate
        ranked = sorted(
            unique.values(),
            key=lambda c: c.score(self.decay_seconds) + self._task_boost(c),
            reverse=True,
        )
        self.current = tuple(ranked[: self.capacity])
        return self.current

    def _task_boost(self, candidate: AttentionCandidate) -> float:
        if not self.task:
            return 0.0
        return 0.20 if self.task.casefold() in candidate.key.casefold() else 0.0

    def primary(self) -> AttentionCandidate | None:
        return self.current[0] if self.current else None

    def explain(self, candidate: AttentionCandidate) -> dict[str, Any]:
        score = candidate.score(self.decay_seconds)
        return {
            "key": candidate.key,
            "score": score,
            "relevance": candidate.relevance,
            "salience": candidate.salience,
            "novelty": candidate.novelty,
            "urgency": candidate.urgency,
            "persistence": candidate.persistence,
            "importance": candidate.importance,
            "task_boost": self._task_boost(candidate),
        }
