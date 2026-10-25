class VoiceProfile:
    def __init__(self, name="Irish-charming"):
        self.name = name

class VoiceRenderer:
    def render(self, text, profile=None):
        return {"text": text, "voice": (profile or VoiceProfile()).name}
