from .base import SensorSample

class Microphone:
    capability = "microphone"

    def listen(self):
        raise NotImplementedError
