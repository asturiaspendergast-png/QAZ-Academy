class VeraRuntime:
    def __init__(self, event_bus, executive):
        self.event_bus = event_bus
        self.executive = executive
        self.running = False

    def start(self):
        self.running = True

    def stop(self):
        self.running = False
