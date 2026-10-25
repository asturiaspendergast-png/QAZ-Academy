class LegacyMemoryAdapter:
    """Keeps the v4.7 VeraMemory available during migration."""
    def __init__(self, legacy_memory):
        self.legacy = legacy_memory

    def learn_text(self, text, source="conversation"):
        return self.legacy.learn_text(text, source=source)

    def remember_exchange(self, user_input, response, weight=1, source="conversation"):
        return self.legacy.remember_exchange(user_input, response, weight=weight, source=source)
