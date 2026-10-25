from .base import SensorSample

class TemperatureSensor:
    capability = "temperature"

    def read(self) -> SensorSample:
        raise NotImplementedError
