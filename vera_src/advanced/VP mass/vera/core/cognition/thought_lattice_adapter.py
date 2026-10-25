class ThoughtLatticeAdapter:
    """Bridge the existing v4.7 ThoughtLattice into the v5 cognition layer."""
    def __init__(self, lattice):
        self.lattice = lattice

    def seed(self, concept, weight=1.0):
        self.lattice.seed_concept(concept, weight=weight)

    def active(self, top_n=5):
        return self.lattice.active_concepts(top_n=top_n)
