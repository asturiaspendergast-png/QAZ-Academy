class Consolidator:
    def select(self, records, threshold=0.5):
        return [r for r in records if r.confidence >= threshold or r.reinforcement > 0]
