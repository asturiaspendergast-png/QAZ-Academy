class CalibrationProfile:
    def __init__(self):
        self.offsets: dict[str, float] = {}
        self.scales: dict[str, float] = {}

    def apply(self, channel: str, value: float) -> float:
        scale = self.scales.get(channel, 1.0)
        offset = self.offsets.get(channel, 0.0)
        return value * scale + offset
