from dataclasses import dataclass

@dataclass
class RelationshipState:
    affection: float = 0.0
    trust: float = 50.0
    familiarity: float = 0.0
    respect: float = 50.0
    frustration: float = 0.0

    def clamp(self):
        for name in ("affection", "trust", "familiarity", "respect", "frustration"):
            value = getattr(self, name)
            setattr(self, name, max(0.0, min(100.0, value)))
