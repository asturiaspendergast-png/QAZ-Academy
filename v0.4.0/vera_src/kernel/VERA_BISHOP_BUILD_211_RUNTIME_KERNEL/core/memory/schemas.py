from dataclasses import dataclass, field
import time

@dataclass
class MemoryItem:
    kind: str
    content: dict
    source: str
    confidence: float = 0.5
    created_at: float = field(default_factory=time.time)
    last_confirmed: float | None = None
    revision: int = 1
    tags: list[str] = field(default_factory=list)
