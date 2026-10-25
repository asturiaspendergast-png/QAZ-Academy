from .base import SensorSample

class InfraredSensor:
    capability = "infrared"

    def read(self) -> SensorSample:
        raise NotImplementedError
