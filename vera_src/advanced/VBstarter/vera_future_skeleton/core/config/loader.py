from dataclasses import asdict
from .schema import RuntimeLimits

class ConfigLoader:
    def __init__(self, limits=None):
        self.limits = limits or RuntimeLimits()

    def to_dict(self):
        return asdict(self.limits)
