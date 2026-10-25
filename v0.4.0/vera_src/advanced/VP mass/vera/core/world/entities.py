from dataclasses import dataclass, field
import uuid

@dataclass
class Entity:
    label: str
    entity_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    attributes: dict = field(default_factory=dict)
    confidence: float = 0.5
