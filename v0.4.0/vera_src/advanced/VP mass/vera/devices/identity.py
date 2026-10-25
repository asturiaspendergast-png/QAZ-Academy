from dataclasses import dataclass

@dataclass
class DeviceIdentity:
    device_id: str
    vendor: str | None = None
    model: str | None = None
    firmware: str | None = None
