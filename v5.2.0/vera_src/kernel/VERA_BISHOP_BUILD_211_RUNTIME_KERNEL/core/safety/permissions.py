class CapabilityGate:
    def __init__(self, permission_manager):
        self.permissions = permission_manager

    def allow(self, capability):
        return self.permissions.allowed(capability)
