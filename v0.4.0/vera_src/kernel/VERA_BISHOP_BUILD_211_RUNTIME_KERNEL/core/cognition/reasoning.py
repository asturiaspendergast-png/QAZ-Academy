class Reasoner:
    def infer(self, facts):
        """Start with explicit, inspectable rules; model calls can be added later."""
        return {"conclusion": None, "confidence": 0.0, "evidence": list(facts)}
