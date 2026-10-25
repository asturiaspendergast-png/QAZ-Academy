from dataclasses import dataclass

@dataclass
class AttentionTarget:
    label: str
    relevance: float = 0.5
    novelty: float = 0.0
    urgency: float = 0.0

class AttentionController:
    def __init__(self):
        self.current: AttentionTarget | None = None

    def select(self, candidates):
        if not candidates:
            self.current = None
            return None
        self.current = max(
            candidates,
            key=lambda c: c.relevance + c.novelty * 0.5 + c.urgency * 0.75,
        )
        return self.current
