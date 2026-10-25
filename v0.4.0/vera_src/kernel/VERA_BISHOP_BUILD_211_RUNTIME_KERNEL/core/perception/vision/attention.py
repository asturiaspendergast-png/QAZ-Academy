class VisualAttention:
    def rank(self, detections):
        return sorted(detections, key=lambda d: d.get("salience", 0), reverse=True)
