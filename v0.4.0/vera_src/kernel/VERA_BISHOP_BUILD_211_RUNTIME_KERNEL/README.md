# Vera Long-Horizon Cognitive Platform - Starter Scaffold

This repository is an architectural scaffold for evolving the existing Vera v4.7 project.
It intentionally separates perception, cognition, learning, memory, personality, executive
control, embodiment, expression, and infrastructure.

The scaffold is not a complete AGI implementation. Interfaces are deliberately small so
future implementations can replace them without rewriting the rest of the system.

Migration rule: preserve the existing v4.7 public behavior first, then route capabilities
through these interfaces one subsystem at a time.

## Build 211 — Runtime Lifecycle Kernel

Build 211 expands the former `app/runtime.py` state toggle into a deterministic lifecycle coordinator. Components start in registration order, stop in reverse order, and are rolled back if startup fails. Shutdown attempts every cleanup hook and preserves failed cleanup targets for retry. Runtime lifecycle events are best-effort: telemetry errors are recorded but do not take authority over runtime state.

The build also establishes `core.events` package-level exports for the canonical `Event`, `EventBus`, and `EventReplay` contracts. A historical same-name implementation formerly stored at `core/events.py` cannot be selected by normal `import core.events` because the package directory takes precedence. Its transitional API is mirrored in `core/events_legacy.py`; the ordered source archive remains the record of its original contents.

### Validation

Run from the project root:

```bash
python -m pytest -q
python -m compileall -q app core ai tests simulation devices
```

The Build 211 validation run completed with 20 tests passing and no compile errors. See `docs/BUILD_211_RUNTIME_KERNEL.md` and `docs/TEST_REPORT_BUILD_211.md` for the implemented contract and test coverage.

This remains a modular cognitive software scaffold, not a claim of human-level intelligence or a complete agent. The next priority is to integrate a testable input-to-decision cycle behind stable event, state, permission, and executive boundaries.

