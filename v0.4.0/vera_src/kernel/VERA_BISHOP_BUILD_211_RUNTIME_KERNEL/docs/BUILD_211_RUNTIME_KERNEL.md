# Vera Bishop — Build 211: Runtime Lifecycle Kernel

**Status:** Implemented as a working revision in this build package; validation in progress.  
**Scope:** Startup/shutdown coordination, lifecycle state, partial-start rollback, lifecycle event publication, and integration tests.  
**Canonical history:** This is a new revision layered on top of the existing scaffold. It does not overwrite the source-history record for the original `app/runtime.py` stub.

## 1. Why this is the next build

The numbered starter source ends with core state, an error taxonomy, event infrastructure, a module registry, shared domain contracts, and validation helpers. The application runtime itself was still a three-method `running = True/False` stub. That left the architecture with defined parts but no reliable owner for bringing those parts online or shutting them down safely.

Build 211 introduces a small lifecycle kernel rather than adding another cognition feature before startup, failure recovery, and shutdown are deterministic.

## 2. Files changed or added

- `app/runtime.py` — expanded runtime state machine, ordered component startup, reverse-order shutdown, partial-start rollback, diagnostic snapshot, and best-effort lifecycle events.
- `app/lifecycle.py` — validates the runtime interface and delegates boot/shutdown without creating a second state owner.
- `core/events/__init__.py` — exposes the canonical package bus, event type, and replay helper from the `core.events` package.
- `core/events_legacy.py` — explicit import path for the older `EventEnvelope`-based bus API, preserving an accessible migration seam despite the original module/package basename collision.
- `tests/test_runtime_lifecycle.py` — lifecycle success/failure/rollback/retry tests.
- `tests/test_event_public_api.py` — checks the package-level event API.

## 3. Runtime states

`STOPPED → STARTING → RUNNING → STOPPING → STOPPED`

A startup or shutdown error moves the runtime to `FAILED`. If a component fails during startup, previously started components are stopped in reverse order. If shutdown has failures, remaining cleanup hooks are recorded so a subsequent `stop()` can retry them. A second `start()` while already running is idempotent; other invalid transitions produce typed Vera errors.

## 4. Ownership boundary

The runtime owns lifecycle sequencing and the registered-component list. It does not own:

- reasoning or hypothesis selection;
- long-term or working memory contents;
- personality and relationship state;
- model/provider routing policy;
- device permissions or actuator safety decisions;
- application-specific response generation.

The `executive` remains injected and exposed for compatibility. It is not silently started or invoked; services with lifecycle hooks must be registered explicitly. This avoids implicit actions during boot.

## 5. Event behavior

Lifecycle events are informative telemetry. Publication failure is captured in a bounded in-memory error list and cannot mask a successful startup/shutdown or replace the actual lifecycle exception. The runtime supports the current package bus API (`publish(Event)`) and an `emit(kind, payload, source=...)` adapter API. The older `core/events.py` implementation has a basename collision with the `core/events/` package: normal `import core.events` resolves to the package, not to the sibling file. Build 211 mirrors the older API into `core/events_legacy.py` so migration callers can explicitly import it while the canonical source archive still preserves the original `core/events.py` content.

## 6. Failure semantics

- A component failure is wrapped in `InitializationError` with component/generation context and chained cause.
- A shutdown attempts all stop hooks even after one fails.
- A failed cleanup remains eligible for a later `stop()` retry.
- `snapshot()` exposes state, generation, registered names, active names, and event error count; it deliberately does not serialize arbitrary internal component objects.
- Component startup and stop methods should be deterministic, bounded, and safe to invoke according to the documented lifecycle contract.

## 7. Validation gates

The automated suite covers: stable state transitions; double-start idempotence; reverse-order stop; rollback when startup fails (including cleanup of the failing component); all-cleanup-attempted semantics; retry after stop failure; invalid registration while running; typed exceptions; event publication; best-effort observability; package exports; explicit legacy-event migration; and concurrent lifecycle-transition rejection.

## 8. Remaining work after Build 211

This build is a safer runtime foundation, not a complete cognitive platform. The next engineering pass should review provider-registry contracts, resolve legacy-versus-package event naming systematically, define a production configuration loader/version contract, and establish end-to-end tests from input signal → observation/event → cognitive candidate → executive arbitration → expression. No LLM should gain direct authority over persistence, permissions, or actuator execution.
