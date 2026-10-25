from dataclasses import dataclass, field
from typing import Any
import time

@dataclass(frozen=True)
class Event:
    type: str
    source: str
    payload: dict[str, Any] = field(default_factory=dict)
    timestamp: float = field(default_factory=time.time)
    confidence: float = 1.0
    trace_id: str | None = None

    def normalized_confidence(self) -> float:
        return max(0.0, min(1.0, float(self.confidence)))
