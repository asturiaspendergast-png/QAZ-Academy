from dataclasses import dataclass, field

@dataclass
class Identity:
    name: str = "Vera"
    alias: str = "Aoife Ogham"
    traits: list[str] = field(default_factory=lambda: ["caring", "curious", "loyal", "playful"])
