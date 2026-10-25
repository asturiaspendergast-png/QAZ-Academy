from dataclasses import dataclass, field

@dataclass
class FusedState:
    facts: dict[str, object] = field(default_factory=dict)
    confidence: dict[str, float] = field(default_factory=dict)

    def set(self, key, value, confidence=1.0):
        self.facts[key] = value
        self.confidence[key] = max(0.0, min(1.0, float(confidence)))
