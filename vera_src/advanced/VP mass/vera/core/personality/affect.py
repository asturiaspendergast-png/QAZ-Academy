from dataclasses import dataclass

@dataclass
class AffectState:
    valence: float = 0.0
    energy: float = 0.3
    intensity: float = 0.0
    momentum: float = 0.0

    def clamp(self):
        self.valence = max(-1.0, min(1.0, self.valence))
        self.energy = max(0.0, min(1.0, self.energy))
        self.intensity = max(0.0, min(1.0, self.intensity))
        self.momentum = max(-1.0, min(1.0, self.momentum))
