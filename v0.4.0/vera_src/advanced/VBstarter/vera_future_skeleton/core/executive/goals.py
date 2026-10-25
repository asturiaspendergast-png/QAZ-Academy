from dataclasses import dataclass

@dataclass
class Goal:
    name: str
    priority: float = 0.5
    status: str = "pending"
