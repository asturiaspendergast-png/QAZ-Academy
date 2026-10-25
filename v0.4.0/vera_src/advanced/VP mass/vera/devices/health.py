from dataclasses import dataclass
import time

@dataclass
class DeviceHealth:
    device_id: str
    healthy: bool = True
    last_seen: float = time.time()
    error: str | None = None
