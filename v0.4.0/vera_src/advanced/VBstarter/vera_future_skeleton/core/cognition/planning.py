from dataclasses import dataclass

@dataclass
class PlanStep:
    name: str
    status: str = "pending"

class Planner:
    def build(self, goal):
        return [PlanStep(name=f"work toward: {goal}")]
