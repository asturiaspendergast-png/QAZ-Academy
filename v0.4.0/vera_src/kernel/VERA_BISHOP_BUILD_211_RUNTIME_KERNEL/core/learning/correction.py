class CorrectionEngine:
    def compare(self, old, new):
        return {"changed": old != new, "old": old, "new": new}
