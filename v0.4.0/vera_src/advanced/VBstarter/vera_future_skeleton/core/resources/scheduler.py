class ResourceScheduler:
    def choose(self, tasks, budget):
        return tasks[:budget]
