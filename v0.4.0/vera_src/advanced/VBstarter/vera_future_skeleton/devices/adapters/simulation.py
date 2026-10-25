from devices.interfaces.base import SensorSample

class SimulatedDevice:
    def __init__(self, device_id="simulated"):
        self.device_id = device_id

    def sample(self, kind, value, confidence=1.0, units=None):
        return SensorSample(
            self.device_id, kind, value, confidence=confidence, units=units
        )
