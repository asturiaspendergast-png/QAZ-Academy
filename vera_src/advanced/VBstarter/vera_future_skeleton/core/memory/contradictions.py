class ContradictionIndex:
    def __init__(self):
        self.conflicts = []

    def add(self, old, new, reason="value_changed"):
        self.conflicts.append({"old": old, "new": new, "reason": reason})
