from .records import LearningRecord

class EpisodicLearner:
    def learn(self, event, source):
        return LearningRecord("episodic", {"event": event}, source, 0.9)
