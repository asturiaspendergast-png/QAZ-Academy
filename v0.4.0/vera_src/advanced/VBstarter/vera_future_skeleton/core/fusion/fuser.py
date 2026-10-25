class SensorFuser:
    def __init__(self):
        self.sources = {}

    def add(self, key, value, confidence, source):
        self.sources.setdefault(key, []).append((value, confidence, source))

    def resolve(self):
        result = {}
        for key, samples in self.sources.items():
            best = max(samples, key=lambda x: x[1])
            result[key] = best
        return result
