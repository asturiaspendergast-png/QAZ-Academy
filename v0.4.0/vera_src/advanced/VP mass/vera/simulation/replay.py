class ReplayScenario:
    def __init__(self, events):
        self.events = list(events)

    def run(self, bus):
        for event in self.events:
            bus.publish(event)
