from dataclasses import dataclass, field
import time

@dataclass
class SensorSample:
    sensor_id: str
    kind: str
    value: object
    timestamp: float = field(default_factory=time.time)
    confidence: float = 1.0
    units: str | None = None
