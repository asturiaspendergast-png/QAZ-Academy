class Embodiment:
    def __init__(self, device_registry):
        self.device_registry = device_registry

    def devices(self):
        return list(self.device_registry.devices.values())
