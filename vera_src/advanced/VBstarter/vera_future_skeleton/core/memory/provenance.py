from dataclasses import dataclass

@dataclass
class Provenance:
    source: str
    origin_id: str | None = None
    transformation: str | None = None
    confidence: float = 0.5
