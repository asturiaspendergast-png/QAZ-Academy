from .base import SensorSample

class LocationSensor:
    capability = "location"

    def position(self) -> SensorSample:
        raise NotImplementedError
