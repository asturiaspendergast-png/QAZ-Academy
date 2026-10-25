"""Vera event envelope and synchronous event bus."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable
from dataclasses import replace
from typing import DefaultDict, List

from .types import EventEnvelope, SCHEMA_VERSION, Timestamp

EventHandler = Callable[[EventEnvelope], None]


class EventBusError(RuntimeError):
    pass


class EventBus:
    def __init__(self) -> None:
        self._subscribers: DefaultDict[str, List[EventHandler]] = defaultdict(list)

    def subscribe(self, kind: str, handler: EventHandler) -> None:
        if not kind.strip():
            raise ValueError("Event kind cannot be empty.")
        if not callable(handler):
            raise TypeError("handler must be callable.")
        if handler not in self._subscribers[kind]:
            self._subscribers[kind].append(handler)

    def unsubscribe(self, kind: str, handler: EventHandler) -> bool:
        handlers = self._subscribers.get(kind)
        if not handlers or handler not in handlers:
            return False
        handlers.remove(handler)
        if not handlers:
            self._subscribers.pop(kind, None)
        return True

    def publish(self, event: EventEnvelope) -> int:
        if not isinstance(event, EventEnvelope):
            raise TypeError("publish() requires EventEnvelope.")
        delivered = 0
        for handler in tuple(self._subscribers.get(event.kind, ())):
            try:
                handler(event)
            except Exception as exc:
                raise EventBusError(
                    f"Handler failed for event {event.kind!r}: {handler!r}"
                ) from exc
            delivered += 1
        return delivered

    def emit(
        self,
        kind: str,
        payload,
        *,
        source: str = "unknown",
        correlation_id: str | None = None,
    ) -> EventEnvelope:
        event = EventEnvelope(
            event_id=__import__("uuid").uuid4().hex,
            kind=kind,
            payload=payload,
            timestamp=Timestamp(),
            source=source,
            schema_version=SCHEMA_VERSION,
            correlation_id=correlation_id,
        )
        self.publish(event)
        return event

    def subscriber_count(self, kind: str | None = None) -> int:
        if kind is not None:
            return len(self._subscribers.get(kind, ()))
        return sum(len(v) for v in self._subscribers.values())

    def kinds(self) -> tuple[str, ...]:
        return tuple(sorted(self._subscribers))


class EventRecorder:
    """Small append-only in-memory recorder useful for tests/replay."""

    def __init__(self) -> None:
        self.events: list[EventEnvelope] = []

    def handler(self, event: EventEnvelope) -> None:
        self.events.append(event)

    def snapshot(self) -> tuple[EventEnvelope, ...]:
        return tuple(self.events)

    def clear(self) -> None:
        self.events.clear()
