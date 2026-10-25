class DeviceRegistry:
    def __init__(self):
        self.devices: dict[str, dict] = {}

    def register(self, device_id: str, kind: str, metadata=None):
        self.devices[device_id] = {
            "id": device_id, "kind": kind, "metadata": metadata or {}
        }

    def get(self, device_id):
        return self.devices.get(device_id)
