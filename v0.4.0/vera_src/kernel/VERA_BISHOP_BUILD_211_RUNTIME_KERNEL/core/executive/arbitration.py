class Arbiter:
    def choose(self, candidates):
        if not candidates:
            return None
        return max(candidates, key=lambda c: c.get("priority", 0.0))
