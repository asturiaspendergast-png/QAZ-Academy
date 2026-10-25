class TimeSync:
    def __init__(self):
        self.offset_seconds = 0.0

    def correct(self, external_timestamp: float, local_timestamp: float) -> None:
        self.offset_seconds = external_timestamp - local_timestamp

    def normalize(self, timestamp: float) -> float:
        return timestamp + self.offset_seconds
