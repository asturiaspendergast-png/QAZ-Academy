from dataclasses import dataclass, field

@dataclass
class SelfState:
    location: object = None
    embodiment_id: str | None = None
    capabilities: dict[str, bool] = field(default_factory=dict)
    limitations: dict[str, str] = field(default_factory=dict)
