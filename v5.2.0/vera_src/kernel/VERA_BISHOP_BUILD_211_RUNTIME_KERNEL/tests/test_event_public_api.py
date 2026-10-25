from core.events import Event, EventBus, EventReplay


def test_package_exports_canonical_event_infrastructure() -> None:
    assert Event.__name__ == "Event"
    assert EventBus.__name__ == "EventBus"
    assert EventReplay.__name__ == "EventReplay"


def test_public_event_bus_delivers_event() -> None:
    bus = EventBus()
    seen = []
    bus.subscribe("health.changed", seen.append)
    event = Event(type="health.changed", source="test", payload={"healthy": True})
    bus.publish(event)
    assert seen == [event]


def test_legacy_event_api_has_explicit_migration_import() -> None:
    from core.events_legacy import EventBus as LegacyEventBus
    from core.types import EventEnvelope, Timestamp
    import uuid

    bus = LegacyEventBus()
    seen = []
    bus.subscribe("legacy.changed", seen.append)
    event = EventEnvelope(
        event_id=uuid.uuid4().hex,
        kind="legacy.changed",
        payload={"source": "compatibility-test"},
        timestamp=Timestamp(),
        source="test",
    )
    assert bus.publish(event) == 1
    assert seen == [event]
