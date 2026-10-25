from dataclasses import dataclass, field
import time

@dataclass
class LearningRecord:
    kind: str
    content: dict
    source: str
    confidence: float = 0.5
    reinforcement: float = 0.0
    created_at: float = field(default_factory=time.time)
