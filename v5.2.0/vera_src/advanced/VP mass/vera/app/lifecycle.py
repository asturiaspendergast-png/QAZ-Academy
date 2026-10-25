class Lifecycle:
    def __init__(self, runtime):
        self.runtime = runtime

    def boot(self):
        self.runtime.start()

    def shutdown(self):
        self.runtime.stop()
