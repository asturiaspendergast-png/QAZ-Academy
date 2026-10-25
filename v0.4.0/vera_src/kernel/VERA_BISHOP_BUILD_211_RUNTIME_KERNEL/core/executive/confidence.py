class ConfidenceGate:
    def allow(self, confidence, threshold=0.6):
        return float(confidence) >= threshold
