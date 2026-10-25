class WorldModel:
    def __init__(self):
        self.entities = {}
        self.state = {}

    def observe(self, key, value, confidence=1.0):
        self.state[key] = {"value": value, "confidence": confidence}

    def get(self, key, default=None):
        return self.state.get(key, default)
