from .base import SensorSample

class DepthSensor:
    capability = "depth"

    def capture_depth(self) -> SensorSample:
        raise NotImplementedError
