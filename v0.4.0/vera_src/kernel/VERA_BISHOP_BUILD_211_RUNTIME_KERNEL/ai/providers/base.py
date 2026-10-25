class ModelProvider:
    name = "base"

    def generate(self, prompt, **kwargs):
        raise NotImplementedError
