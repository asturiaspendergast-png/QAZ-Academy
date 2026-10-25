DEFAULT_OCEAN = {
    "openness": 0.75,
    "conscientiousness": 0.65,
    "extraversion": 0.70,
    "agreeableness": 0.60,
    "neuroticism": 0.35,
}

class OceanTraits:
    def __init__(self, values=None):
        self.values = dict(DEFAULT_OCEAN)
        for key, value in (values or {}).items():
            if key in self.values:
                self.values[key] = max(0.0, min(1.0, float(value)))

    def __getitem__(self, key):
        return self.values[key]
