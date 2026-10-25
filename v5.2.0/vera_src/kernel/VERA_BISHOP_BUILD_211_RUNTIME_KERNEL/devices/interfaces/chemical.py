from .base import SensorSample

class ChemicalSensor:
    capability = "chemical"

    def read(self) -> SensorSample:
        raise NotImplementedError
