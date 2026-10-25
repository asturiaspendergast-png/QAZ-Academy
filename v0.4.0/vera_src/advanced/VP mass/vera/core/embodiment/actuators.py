class ActuatorHub:
    def command(self, name, payload):
        return {"name": name, "payload": payload}
