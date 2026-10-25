class CompatibilityBridge:
    """Routes old v4.7 objects into new interfaces during migration."""
    def __init__(self, brain, memory, personality):
        self.brain = brain
        self.memory = memory
        self.personality = personality
