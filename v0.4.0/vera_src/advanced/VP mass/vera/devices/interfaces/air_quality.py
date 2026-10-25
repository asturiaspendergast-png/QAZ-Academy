from .base import SensorSample

class AirQualitySensor:
    capability = "air_quality"

    def read(self) -> SensorSample:
        raise NotImplementedError
