class BehavioralProfile:
    def __init__(self, ocean):
        self.ocean = ocean

    def curiosity(self):
        return 0.65 * self.ocean["openness"] + 0.20 * self.ocean["extraversion"] + 0.15 * self.ocean["conscientiousness"]

    def empathy(self):
        return 0.65 * self.ocean["agreeableness"] + 0.20 * self.ocean["openness"] + 0.15 * (1 - self.ocean["neuroticism"])
