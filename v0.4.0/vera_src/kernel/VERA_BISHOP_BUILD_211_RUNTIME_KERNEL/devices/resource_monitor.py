class ResourceMonitor:
    def snapshot(self) -> dict:
        return {
            "battery": None,
            "cpu_load": None,
            "memory_used": None,
            "temperature": None,
            "network": None,
        }
