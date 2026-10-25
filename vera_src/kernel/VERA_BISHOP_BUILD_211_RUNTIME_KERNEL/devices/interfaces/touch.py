from .base import SensorSample

class TouchSensor:
    capability = "touch"

    def read(self) -> SensorSample:
        raise NotImplementedError
