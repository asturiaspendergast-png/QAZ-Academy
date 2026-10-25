class BackgroundConsolidator:
    def run(self, learner, records):
        return learner.select(records)
