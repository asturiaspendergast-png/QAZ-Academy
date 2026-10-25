class SelfCapabilityModel:
    def __init__(self, registry):
        self.registry = registry

    def can(self, capability):
        return self.registry.available(capability)
