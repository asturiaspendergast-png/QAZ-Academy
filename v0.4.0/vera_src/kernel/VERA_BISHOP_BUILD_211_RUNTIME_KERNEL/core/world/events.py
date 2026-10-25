class WorldEventStore:
    def __init__(self):
        self.events = []

    def append(self, event):
        self.events.append(event)
