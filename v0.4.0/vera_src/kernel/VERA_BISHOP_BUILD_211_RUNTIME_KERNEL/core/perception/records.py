from dataclasses import dataclass, field
from typing import Any

@dataclass
class Observation:
    modality: str
    kind: str
    data: Any
    source: str
    timestamp: float
    confidence: float = 1.0
    metadata: dict[str, Any] = field(default_factory=dict)
