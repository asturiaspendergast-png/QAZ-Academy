class FaultInjector:
    def sensor_failure(self, name):
        return {"fault": "sensor_failure", "sensor": name}

    def network_loss(self):
        return {"fault": "network_loss"}
