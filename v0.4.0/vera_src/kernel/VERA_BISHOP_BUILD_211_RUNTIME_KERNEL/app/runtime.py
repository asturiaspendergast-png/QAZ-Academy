"""Vera Bishop runtime lifecycle kernel.

The runtime coordinates service startup and shutdown. It does not perform
reasoning, retrieve memory, choose personality, execute device actions, or
select an AI model. Those responsibilities remain with the injected services.

Compatibility: ``VeraRuntime(event_bus, executive)`` remains a valid
constructor call. Lifecycle-aware components can be supplied at construction
or registered while the runtime is stopped.
"""
from __future__ import annotations

from enum import Enum
from threading import RLock
from typing import Any, Iterable

from core.errors import InitializationError, RuntimeErrorBase, ShutdownError


class RuntimeState(str, Enum):
    STOPPED = "stopped"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    FAILED = "failed"


class VeraRuntime:
    """Own deterministic lifecycle sequencing for injected Vera services.

    Component contract:
      * ``start()`` is optional and must raise when startup fails.
      * ``stop()`` is optional and should tolerate cleanup after partial startup.
      * Components start in registration order and stop in reverse order.

    Failures do not prevent cleanup attempts on other components. Event
    telemetry is best-effort and must never be allowed to mask lifecycle
    failures.
    """

    def __init__(
        self,
        event_bus: Any,
        executive: Any,
        components: Iterable[Any] = (),
    ) -> None:
        self.event_bus = event_bus
        self.executive = executive
        self._state = RuntimeState.STOPPED
        self._components: list[tuple[str, Any]] = []
        self._started_components: list[tuple[str, Any]] = []
        self._generation = 0
        self._event_errors: list[str] = []
        self._lock = RLock()
        for component in components:
            self.add_component(component)

    @property
    def state(self) -> RuntimeState:
        with self._lock:
            return self._state

    @property
    def running(self) -> bool:
        return self.state is RuntimeState.RUNNING

    @property
    def event_errors(self) -> tuple[str, ...]:
        """Return a read-only copy of best-effort event publishing errors."""
        with self._lock:
            return tuple(self._event_errors)

    def add_component(self, component: Any, name: str | None = None) -> str:
        """Register a lifecycle component; registration is stopped-only."""
        if component is None:
            raise TypeError("component cannot be None")

        start_hook = getattr(component, "start", None)
        stop_hook = getattr(component, "stop", None)
        if start_hook is not None and not callable(start_hook):
            raise TypeError("component.start must be callable when provided")
        if stop_hook is not None and not callable(stop_hook):
            raise TypeError("component.stop must be callable when provided")

        resolved_name = name or getattr(component, "name", None) or type(component).__name__
        if not isinstance(resolved_name, str) or not resolved_name.strip():
            raise ValueError("component name must be a non-empty string")

        with self._lock:
            if self._state is not RuntimeState.STOPPED:
                raise RuntimeErrorBase(
                    "Components may only be registered while VeraRuntime is stopped.",
                    context={"state": self._state.value, "component": resolved_name},
                )
            if any(existing_name == resolved_name for existing_name, _ in self._components):
                raise ValueError(f"duplicate runtime component name: {resolved_name}")
            self._components.append((resolved_name, component))
        return resolved_name

    def start(self) -> "VeraRuntime":
        """Start registered components; roll back earlier components on failure."""
        with self._lock:
            if self._state is RuntimeState.RUNNING:
                return self
            if self._state is not RuntimeState.STOPPED:
                raise InitializationError(
                    "Runtime cannot start from its current state; call stop() to reset a failed runtime.",
                    context={"state": self._state.value},
                )
            self._state = RuntimeState.STARTING
            components = tuple(self._components)
            self._generation += 1
            generation = self._generation

        self._emit("runtime.starting", {"generation": generation})
        started: list[tuple[str, Any]] = []

        for name, component in components:
            try:
                hook = getattr(component, "start", None)
                if callable(hook):
                    hook()
                started.append((name, component))
            except Exception as exc:
                remaining: list[tuple[str, Any]] = []
                rollback_errors: list[dict[str, str]] = []
                # Include the failing component: start() may have allocated a
                # resource before raising, so its stop hook gets a cleanup chance.
                attempted = started + [(name, component)]
                for started_name, started_component in reversed(attempted):
                    try:
                        stop_hook = getattr(started_component, "stop", None)
                        if callable(stop_hook):
                            stop_hook()
                    except Exception as rollback_exc:
                        remaining.append((started_name, started_component))
                        rollback_errors.append({
                            "component": started_name,
                            "error": f"{type(rollback_exc).__name__}: {rollback_exc}",
                        })

                # Restore registration order among components requiring another cleanup attempt.
                remaining.reverse()
                with self._lock:
                    self._started_components = remaining
                    self._state = RuntimeState.FAILED

                context = {
                    "failed_component": name,
                    "generation": generation,
                    "rollback_errors": rollback_errors,
                }
                self._emit("runtime.start_failed", context)
                raise InitializationError(
                    f"Vera runtime failed to start component {name!r}.",
                    context=context,
                    cause=exc,
                ) from exc

        with self._lock:
            self._started_components = started
            self._state = RuntimeState.RUNNING
        self._emit("runtime.started", {"generation": generation, "components": [n for n, _ in started]})
        return self

    def stop(self) -> "VeraRuntime":
        """Stop all active components in reverse order, attempting every cleanup."""
        with self._lock:
            if self._state is RuntimeState.STOPPED:
                return self
            if self._state in (RuntimeState.STARTING, RuntimeState.STOPPING):
                raise ShutdownError(
                    "Runtime cannot be stopped during another lifecycle transition.",
                    context={"state": self._state.value},
                )
            self._state = RuntimeState.STOPPING
            started = tuple(self._started_components)
            generation = self._generation

        self._emit("runtime.stopping", {"generation": generation})
        remaining: list[tuple[str, Any]] = []
        failures: list[dict[str, str]] = []
        for name, component in reversed(started):
            try:
                hook = getattr(component, "stop", None)
                if callable(hook):
                    hook()
            except Exception as exc:
                remaining.append((name, component))
                failures.append({
                    "component": name,
                    "error": f"{type(exc).__name__}: {exc}",
                })

        # Preserve registration order for retry on the next stop() call.
        remaining.reverse()
        with self._lock:
            self._started_components = remaining
            self._state = RuntimeState.FAILED if failures else RuntimeState.STOPPED

        if failures:
            context = {"generation": generation, "shutdown_errors": failures}
            self._emit("runtime.stop_failed", context)
            raise ShutdownError(
                "One or more Vera runtime components failed to stop; all cleanup hooks were attempted.",
                context=context,
            )

        self._emit("runtime.stopped", {"generation": generation})
        return self

    def snapshot(self) -> dict[str, Any]:
        """Expose a bounded diagnostic snapshot without leaking component state."""
        with self._lock:
            return {
                "state": self._state.value,
                "running": self._state is RuntimeState.RUNNING,
                "generation": self._generation,
                "registered_components": [name for name, _ in self._components],
                "active_components": [name for name, _ in self._started_components],
                "event_error_count": len(self._event_errors),
            }

    def _emit(self, kind: str, payload: dict[str, Any]) -> None:
        """Publish lifecycle events through either supported bus shape.

        Canonical package bus: ``publish(core.events.types.Event)``.
        Legacy adapter shape: ``emit(kind, payload, source=...)``.
        Publishing is observability, never an authority over lifecycle.
        """
        bus = self.event_bus
        if bus is None:
            return
        try:
            emit_hook = getattr(bus, "emit", None)
            if callable(emit_hook):
                emit_hook(kind, payload, source="app.runtime")
                return
            publish_hook = getattr(bus, "publish", None)
            if not callable(publish_hook):
                raise TypeError("event_bus must provide publish(event) or emit(kind, payload)")
            from core.events.types import Event
            publish_hook(Event(type=kind, source="app.runtime", payload=dict(payload)))
        except Exception as exc:
            message = f"{kind}: {type(exc).__name__}: {exc}"
            with self._lock:
                self._event_errors.append(message)
                self._event_errors = self._event_errors[-100:]
