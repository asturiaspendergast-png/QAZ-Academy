from dataclasses import dataclass, field
import time

@dataclass
class WorkingItem:
    label: str
    salience: float = 1.0
    relevance: float = 0.5
    emotional_weight: float = 0.0
    source: str | None = None
    created_at: float = field(default_factory=time.time)

    def activation(self, now=None):
        now = now or time.time()
        age_minutes = max(0.0, (now - self.created_at) / 60.0)
        recency = 1.0 / (1.0 + age_minutes)
        return self.salience * (0.5 + self.relevance) * (1.0 + self.emotional_weight) * recency

class BoundedWorkingMemory:
    def __init__(self, capacity=7):
        self.capacity = max(1, int(capacity))
        self.items: list[WorkingItem] = []

    def note(self, item: WorkingItem):
        self.items = [x for x in self.items if x.label != item.label]
        self.items.append(item)
        self._trim()

    def _trim(self):
        while len(self.items) > self.capacity:
            weakest = min(self.items, key=lambda x: x.activation())
            self.items.remove(weakest)
