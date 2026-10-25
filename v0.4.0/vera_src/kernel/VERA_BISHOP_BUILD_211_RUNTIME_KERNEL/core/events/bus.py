from collections import defaultdict
from collections.abc import Callable
from .types import Event

class EventBus:
    def __init__(self):
        self._subscribers = defaultdict(list)

    def subscribe(self, event_type: str, callback: Callable[[Event], None]):
        self._subscribers[event_type].append(callback)

    def publish(self, event: Event):
        for callback in tuple(self._subscribers.get(event.type, ())):
            callback(event)
