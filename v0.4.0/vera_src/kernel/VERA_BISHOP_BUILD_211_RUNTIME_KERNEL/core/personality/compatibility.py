class LegacyPersonalityAdapter:
    """Wraps the existing core.personality.Personality during phased migration."""
    def __init__(self, legacy):
        self.legacy = legacy

    @property
    def valence(self):
        return self.legacy.valence

    @property
    def energy(self):
        return self.legacy.energy

    @property
    def affection(self):
        return self.legacy.affection
