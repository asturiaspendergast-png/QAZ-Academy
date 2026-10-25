from .records import Observation

class PerceptionPipeline:
    def __init__(self, event_bus=None):
        self.event_bus = event_bus

    def ingest(self, observation: Observation):
        if self.event_bus:
            from core.events.types import Event
            self.event_bus.publish(Event(
                type=f"perception.{observation.kind}",
                source=observation.source,
                payload={"observation": observation},
                timestamp=observation.timestamp,
                confidence=observation.confidence,
            ))
        return observation
