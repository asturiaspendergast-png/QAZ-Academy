class Executive:
    def __init__(self, arbiter, confidence_gate):
        self.arbiter = arbiter
        self.confidence_gate = confidence_gate

    def decide(self, candidates):
        return self.arbiter.choose(candidates)
