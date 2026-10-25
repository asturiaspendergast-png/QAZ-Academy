class PermissionManager:
    def __init__(self):
        self.grants: dict[str, bool] = {}

    def set_grant(self, capability: str, granted: bool):
        self.grants[capability] = bool(granted)

    def allowed(self, capability: str) -> bool:
        return self.grants.get(capability, False)
