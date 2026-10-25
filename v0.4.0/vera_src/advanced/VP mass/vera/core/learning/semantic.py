from .records import LearningRecord

class SemanticLearner:
    def learn(self, fact, source, confidence=0.6):
        return LearningRecord("semantic", {"fact": fact}, source, confidence)
