from .base import SensorSample

class PressureSensor:
    capability = "pressure"

    def read(self) -> SensorSample:
        raise NotImplementedError
