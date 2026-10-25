from __future__ import annotations

import pytest

from app.lifecycle import Lifecycle
from app.runtime import RuntimeState, VeraRuntime
from core.errors import InitializationError, RuntimeErrorBase, ShutdownError
from core.events import EventBus
from core.events.types import Event


class SpyComponent:
    def __init__(self, name: str, log: list[str], *, start_error: Exception | None = None, stop_errors: int = 0):
        self.name = name
        self.log = log
        self.start_error = start_error
        self.stop_errors = stop_errors

    def start(self) -> None:
        self.log.append(f"start:{self.name}")
        if self.start_error is not None:
            raise self.start_error

    def stop(self) -> None:
        self.log.append(f"stop:{self.name}")
        if self.stop_errors > 0:
            self.stop_errors -= 1
            raise RuntimeError(f"temporary stop failure: {self.name}")


def make_runtime(*components: SpyComponent, bus: EventBus | None = None) -> VeraRuntime:
    return VeraRuntime(bus or EventBus(), executive=object(), components=components)


def test_runtime_starts_in_order_and_stops_in_reverse_order() -> None:
    log: list[str] = []
    runtime = make_runtime(SpyComponent("devices", log), SpyComponent("cognition", log))

    runtime.start()
    assert runtime.state is RuntimeState.RUNNING
    assert runtime.running
    assert log == ["start:devices", "start:cognition"]

    runtime.stop()
    assert runtime.state is RuntimeState.STOPPED
    assert not runtime.running
    assert log == ["start:devices", "start:cognition", "stop:cognition", "stop:devices"]


def test_start_is_idempotent_while_running() -> None:
    log: list[str] = []
    runtime = make_runtime(SpyComponent("service", log))
    assert runtime.start() is runtime
    assert runtime.start() is runtime
    assert log == ["start:service"]
    runtime.stop()


def test_start_failure_rolls_back_prior_components_and_requires_reset() -> None:
    log: list[str] = []
    runtime = make_runtime(
        SpyComponent("first", log),
        SpyComponent("broken", log, start_error=ValueError("boot error")),
    )

    with pytest.raises(InitializationError) as caught:
        runtime.start()

    assert caught.value.context["failed_component"] == "broken"
    assert log == ["start:first", "start:broken", "stop:broken", "stop:first"]
    assert runtime.state is RuntimeState.FAILED
    with pytest.raises(InitializationError):
        runtime.start()
    runtime.stop()
    assert runtime.state is RuntimeState.STOPPED


def test_shutdown_attempts_all_components_and_can_retry_failed_cleanup() -> None:
    log: list[str] = []
    fragile = SpyComponent("fragile", log, stop_errors=1)
    stable = SpyComponent("stable", log)
    runtime = make_runtime(fragile, stable)
    runtime.start()

    with pytest.raises(ShutdownError) as caught:
        runtime.stop()

    assert caught.value.context["shutdown_errors"][0]["component"] == "fragile"
    assert log[-2:] == ["stop:stable", "stop:fragile"]
    assert runtime.state is RuntimeState.FAILED
    assert runtime.snapshot()["active_components"] == ["fragile"]

    runtime.stop()
    assert runtime.state is RuntimeState.STOPPED
    assert log[-1] == "stop:fragile"


def test_registration_is_stopped_only_and_names_must_be_unique() -> None:
    log: list[str] = []
    first = SpyComponent("first", log)
    runtime = make_runtime(first)
    with pytest.raises(ValueError, match="duplicate"):
        runtime.add_component(SpyComponent("other", log), name="first")
    runtime.start()
    with pytest.raises(RuntimeErrorBase):
        runtime.add_component(SpyComponent("late", log))
    runtime.stop()


def test_lifecycle_events_use_canonical_event_contract() -> None:
    bus = EventBus()
    received: list[Event] = []
    bus.subscribe("runtime.started", received.append)
    bus.subscribe("runtime.stopped", received.append)
    runtime = make_runtime(SpyComponent("service", []), bus=bus)

    runtime.start()
    runtime.stop()

    assert [event.type for event in received] == ["runtime.started", "runtime.stopped"]
    assert all(event.source == "app.runtime" for event in received)


def test_event_failures_do_not_break_lifecycle() -> None:
    class BrokenBus:
        def publish(self, event):
            raise RuntimeError("observer is broken")

    runtime = VeraRuntime(BrokenBus(), executive=object())
    runtime.start()
    assert runtime.running
    assert runtime.event_errors
    runtime.stop()
    assert runtime.state is RuntimeState.STOPPED


def test_lifecycle_facade_delegates_and_returns_runtime() -> None:
    runtime = make_runtime()
    facade = Lifecycle(runtime)
    assert facade.boot() is runtime
    assert facade.shutdown() is runtime


def test_snapshot_is_diagnostic_not_component_serialization() -> None:
    log: list[str] = []
    runtime = make_runtime(SpyComponent("memory", log))
    runtime.start()
    snapshot = runtime.snapshot()
    assert snapshot == {
        "state": "running",
        "running": True,
        "generation": 1,
        "registered_components": ["memory"],
        "active_components": ["memory"],
        "event_error_count": 0,
    }
    runtime.stop()


def test_concurrent_start_and_stop_do_not_enter_duplicate_transitions() -> None:
    from threading import Event, Thread

    entered = Event()
    release = Event()
    log: list[str] = []

    class SlowStart(SpyComponent):
        def start(self) -> None:
            log.append("start:slow")
            entered.set()
            if not release.wait(timeout=2):
                raise TimeoutError("test did not release start hook")

    runtime = make_runtime(SlowStart("slow", log))
    failures: list[BaseException] = []

    def run_start() -> None:
        try:
            runtime.start()
        except BaseException as exc:  # captured for assertion in the main test thread
            failures.append(exc)

    worker = Thread(target=run_start, daemon=True)
    worker.start()
    assert entered.wait(timeout=2)
    assert runtime.state is RuntimeState.STARTING

    with pytest.raises(InitializationError):
        runtime.start()
    with pytest.raises(ShutdownError):
        runtime.stop()

    release.set()
    worker.join(timeout=2)
    assert not worker.is_alive()
    assert failures == []
    assert runtime.state is RuntimeState.RUNNING
    runtime.stop()
