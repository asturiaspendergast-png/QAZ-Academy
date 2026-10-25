from .base import SensorSample

class MotionSensor:
    capability = "accelerometer"

    def read(self) -> SensorSample:
        raise NotImplementedError
