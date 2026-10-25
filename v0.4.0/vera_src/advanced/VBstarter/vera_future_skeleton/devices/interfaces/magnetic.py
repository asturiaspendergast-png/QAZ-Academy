from .base import SensorSample

class MagneticSensor:
    capability = "magnetic"

    def read(self) -> SensorSample:
        raise NotImplementedError
