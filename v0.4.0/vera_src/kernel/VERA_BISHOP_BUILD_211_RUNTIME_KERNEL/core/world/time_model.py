import time

class TimeModel:
    def now(self):
        return time.time()

    def elapsed(self, then):
        return max(0.0, self.now() - then)
