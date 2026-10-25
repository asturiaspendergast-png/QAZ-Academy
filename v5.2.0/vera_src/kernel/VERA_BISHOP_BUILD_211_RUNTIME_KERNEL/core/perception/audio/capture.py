class AudioCapture:
    def __init__(self, microphone):
        self.microphone = microphone

    def frame(self):
        return self.microphone.listen()
