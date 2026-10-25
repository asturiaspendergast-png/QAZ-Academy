class ProviderRegistry:
    def __init__(self):
        self.providers = {}

    def register(self, provider):
        self.providers[provider.name] = provider

    def select(self, preferred=None):
        if preferred and preferred in self.providers:
            return self.providers[preferred]
        return next(iter(self.providers.values()), None)
