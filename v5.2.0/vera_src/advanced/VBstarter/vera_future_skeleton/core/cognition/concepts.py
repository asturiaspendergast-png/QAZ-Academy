from dataclasses import dataclass, field

@dataclass
class Concept:
    name: str
    associations: dict[str, float] = field(default_factory=dict)
    activation: float = 0.0

class ConceptNetwork:
    def __init__(self):
        self.nodes = {}

    def get_or_create(self, name):
        return self.nodes.setdefault(name, Concept(name))

    def link(self, a, b, strength=1.0):
        self.get_or_create(a).associations[b] = strength
