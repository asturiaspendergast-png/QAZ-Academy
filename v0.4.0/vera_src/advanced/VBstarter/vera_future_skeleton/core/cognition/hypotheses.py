from dataclasses import dataclass, field

@dataclass
class Hypothesis:
    statement: str
    confidence: float = 0.5
    evidence: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)

class HypothesisSet:
    def __init__(self):
        self.items: list[Hypothesis] = []

    def rank(self):
        return sorted(self.items, key=lambda h: h.confidence, reverse=True)
