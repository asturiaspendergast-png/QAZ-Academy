class SpatialModel:
    def __init__(self):
        self.position = None
        self.orientation = None
        self.landmarks = {}

    def update(self, position=None, orientation=None):
        if position is not None:
            self.position = position
        if orientation is not None:
            self.orientation = orientation
