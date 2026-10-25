from dataclasses import dataclass
import time

@dataclass
class Telemetry:
    name: str
    value: float | int | str
    timestamp: float = time.time()

class TelemetrySink:
    def emit(self, telemetry: Telemetry):
        pass
