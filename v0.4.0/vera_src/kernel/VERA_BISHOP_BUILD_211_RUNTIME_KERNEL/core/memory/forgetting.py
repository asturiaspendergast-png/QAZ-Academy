import time

class ForgettingPolicy:
    def score(self, item):
        age = time.time() - item.created_at
        freshness = 1.0 / (1.0 + age / 86400.0)
        return freshness * item.confidence
