class FaultManager:
    def isolate(self, component, reason):
        return {"component": component, "isolated": True, "reason": reason}
