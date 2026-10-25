from .base import SensorSample

class Camera:
    capability = "camera"

    def capture(self) -> SensorSample:
        raise NotImplementedError
