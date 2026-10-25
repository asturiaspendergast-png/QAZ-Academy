from .records import LearningRecord

class ProceduralLearner:
    def learn(self, procedure, outcome, source):
        confidence = 0.8 if outcome else 0.3
        return LearningRecord("procedural", {"procedure": procedure, "outcome": outcome}, source, confidence)
