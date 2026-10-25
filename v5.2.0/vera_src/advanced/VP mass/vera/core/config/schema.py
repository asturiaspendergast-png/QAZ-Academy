from dataclasses import dataclass

@dataclass
class RuntimeLimits:
    max_working_memory_items: int = 7
    max_background_tasks: int = 4
    max_event_queue: int = 1000
    low_power_threshold: float = 0.15
