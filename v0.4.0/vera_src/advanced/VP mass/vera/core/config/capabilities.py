from dataclasses import dataclass, field

@dataclass
class Capability:
    name: str
    available: bool = False
    permission_granted: bool = False
    metadata: dict = field(default_factory=dict)

class CapabilityRegistry:
    def __init__(self):
        self._items: dict[str, Capability] = {}

    def register(self, capability: Capability):
        self._items[capability.name] = capability

    def get(self, name: str):
        return self._items.get(name)

    def available(self, name: str) -> bool:
        cap = self.get(name)
        return bool(cap and cap.available and cap.permission_granted)
