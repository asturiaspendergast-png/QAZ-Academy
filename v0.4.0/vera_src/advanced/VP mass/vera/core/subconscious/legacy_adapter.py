class LegacySubconsciousAdapter:
    def __init__(self, legacy_loop):
        self.legacy = legacy_loop

    def start(self):
        return self.legacy.start()

    def stop(self):
        return self.legacy.stop()
