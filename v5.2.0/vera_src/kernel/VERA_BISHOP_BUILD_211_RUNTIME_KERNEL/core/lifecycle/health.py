class HealthMonitor:
    def check(self, components):
        return {name: "ok" for name in components}
