class VisionCapture:
    def __init__(self, camera):
        self.camera = camera

    def frame(self):
        return self.camera.capture()
