class SceneAnalyzer:
    def analyze(self, frame):
        """Adapter point for classical or ML vision models."""
        return {"objects": [], "scene": None, "confidence": 0.0}
