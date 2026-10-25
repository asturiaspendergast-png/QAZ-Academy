# VERA BISHOP — MASTER SOURCE DOCUMENT 001–260

Recovery build date: 2026-09-15 16:53 UTC

## Purpose

This is the consolidated source-recovery document for the Vera Bishop Long-Horizon Cognitive Platform. It preserves the exact ordered script archive currently recoverable from the project's archived source bundle, followed by a 211–260 recovery register. No missing source code is fabricated.

## Source-of-Record Rules

- **Canonical numbered source:** `VERA_ALL_SCRIPTS_ORDERED.txt`, which explicitly records SCRIPT 001 / 210 through SCRIPT 210 / 210.
- **Original scaffold provenance:** the 208-file Script Workbook and the corresponding starter scaffold archive.
- **Later conversation revisions:** preserved separately from canonical scaffold source when they are known to differ.
- **Unrecovered material:** marked as missing/recovery-required rather than reconstructed as fact.

## Recovery Findings

The recovered ordered archive resolves the earlier numbering ambiguity: the project has an explicit canonical 001–210 numbered source sequence. The older Script Workbook describes 208 starter files, while the ordered source archive adds two later core files/overlays, bringing the numbered source set to 210.

The original recovery pass did not locate a historical numbered source bundle for 211–260. This build now adds **Build 211 — Runtime Lifecycle Kernel** as a new, clearly labeled implementation revision; it is not claimed to be recovered historical code from an earlier chat. Entries 212–260 remain marked recovery-required until exact source is found or the user explicitly commissions new numbered implementations.

## Canonical Script Index 001–210

| Number | Canonical Path | Source State |
|---:|---|---|
| 001 | `core/config/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 002 | `core/config/capabilities.py` | AUTHORITATIVE ORDERED SOURCE |
| 003 | `core/config/loader.py` | AUTHORITATIVE ORDERED SOURCE |
| 004 | `core/config/schema.py` | AUTHORITATIVE ORDERED SOURCE |
| 005 | `core/events/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 006 | `core/events/bus.py` | AUTHORITATIVE ORDERED SOURCE |
| 007 | `core/events/replay.py` | AUTHORITATIVE ORDERED SOURCE |
| 008 | `core/events/types.py` | AUTHORITATIVE ORDERED SOURCE |
| 009 | `core/lifecycle/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 010 | `core/lifecycle/faults.py` | AUTHORITATIVE ORDERED SOURCE |
| 011 | `core/lifecycle/health.py` | AUTHORITATIVE ORDERED SOURCE |
| 012 | `core/lifecycle/update.py` | AUTHORITATIVE ORDERED SOURCE |
| 013 | `core/lifecycle/versioning.py` | AUTHORITATIVE ORDERED SOURCE |
| 014 | `core/observability/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 015 | `core/observability/telemetry.py` | AUTHORITATIVE ORDERED SOURCE |
| 016 | `core/observability/tracing.py` | AUTHORITATIVE ORDERED SOURCE |
| 017 | `core/resources/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 018 | `core/resources/network.py` | AUTHORITATIVE ORDERED SOURCE |
| 019 | `core/resources/power.py` | AUTHORITATIVE ORDERED SOURCE |
| 020 | `core/resources/scheduler.py` | AUTHORITATIVE ORDERED SOURCE |
| 021 | `core/resources/storage.py` | AUTHORITATIVE ORDERED SOURCE |
| 022 | `core/safety/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 023 | `core/safety/audit.py` | AUTHORITATIVE ORDERED SOURCE |
| 024 | `core/safety/permissions.py` | AUTHORITATIVE ORDERED SOURCE |
| 025 | `core/safety/privacy.py` | AUTHORITATIVE ORDERED SOURCE |
| 026 | `core/safety/retention.py` | AUTHORITATIVE ORDERED SOURCE |
| 027 | `core/safety/threat_model.py` | AUTHORITATIVE ORDERED SOURCE |
| 028 | `core/time/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 029 | `core/time/clock.py` | AUTHORITATIVE ORDERED SOURCE |
| 030 | `core/time/time_sync.py` | AUTHORITATIVE ORDERED SOURCE |
| 031 | `core/world/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 032 | `core/world/entities.py` | AUTHORITATIVE ORDERED SOURCE |
| 033 | `core/world/events.py` | AUTHORITATIVE ORDERED SOURCE |
| 034 | `core/world/locations.py` | AUTHORITATIVE ORDERED SOURCE |
| 035 | `core/world/objects.py` | AUTHORITATIVE ORDERED SOURCE |
| 036 | `core/world/people.py` | AUTHORITATIVE ORDERED SOURCE |
| 037 | `core/world/spatial.py` | AUTHORITATIVE ORDERED SOURCE |
| 038 | `core/world/time_model.py` | AUTHORITATIVE ORDERED SOURCE |
| 039 | `core/world/world_model.py` | AUTHORITATIVE ORDERED SOURCE |
| 040 | `core/fusion/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 041 | `core/fusion/fuser.py` | AUTHORITATIVE ORDERED SOURCE |
| 042 | `core/fusion/state.py` | AUTHORITATIVE ORDERED SOURCE |
| 043 | `core/perception/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 044 | `core/perception/audio/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 045 | `core/perception/audio/capture.py` | AUTHORITATIVE ORDERED SOURCE |
| 046 | `core/perception/audio/sound_events.py` | AUTHORITATIVE ORDERED SOURCE |
| 047 | `core/perception/audio/speaker_identity.py` | AUTHORITATIVE ORDERED SOURCE |
| 048 | `core/perception/audio/stt.py` | AUTHORITATIVE ORDERED SOURCE |
| 049 | `core/perception/chemical/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 050 | `core/perception/chemical/hazards.py` | AUTHORITATIVE ORDERED SOURCE |
| 051 | `core/perception/environment/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 052 | `core/perception/environment/interpret.py` | AUTHORITATIVE ORDERED SOURCE |
| 053 | `core/perception/location/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 054 | `core/perception/location/location.py` | AUTHORITATIVE ORDERED SOURCE |
| 055 | `core/perception/motion/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 056 | `core/perception/motion/activity.py` | AUTHORITATIVE ORDERED SOURCE |
| 057 | `core/perception/motion/orientation.py` | AUTHORITATIVE ORDERED SOURCE |
| 058 | `core/perception/pipeline.py` | AUTHORITATIVE ORDERED SOURCE |
| 059 | `core/perception/records.py` | AUTHORITATIVE ORDERED SOURCE |
| 060 | `core/perception/touch/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 061 | `core/perception/touch/gestures.py` | AUTHORITATIVE ORDERED SOURCE |
| 062 | `core/perception/vision/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 063 | `core/perception/vision/attention.py` | AUTHORITATIVE ORDERED SOURCE |
| 064 | `core/perception/vision/capture.py` | AUTHORITATIVE ORDERED SOURCE |
| 065 | `core/perception/vision/face_identity.py` | AUTHORITATIVE ORDERED SOURCE |
| 066 | `core/perception/vision/ocr.py` | AUTHORITATIVE ORDERED SOURCE |
| 067 | `core/perception/vision/scene.py` | AUTHORITATIVE ORDERED SOURCE |
| 068 | `core/cognition/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 069 | `core/cognition/attention.py` | AUTHORITATIVE ORDERED SOURCE |
| 070 | `core/cognition/causal.py` | AUTHORITATIVE ORDERED SOURCE |
| 071 | `core/cognition/cellular_memory.py` | AUTHORITATIVE ORDERED SOURCE |
| 072 | `core/cognition/concepts.py` | AUTHORITATIVE ORDERED SOURCE |
| 073 | `core/cognition/hypotheses.py` | AUTHORITATIVE ORDERED SOURCE |
| 074 | `core/cognition/metacognition.py` | AUTHORITATIVE ORDERED SOURCE |
| 075 | `core/cognition/planning.py` | AUTHORITATIVE ORDERED SOURCE |
| 076 | `core/cognition/prediction.py` | AUTHORITATIVE ORDERED SOURCE |
| 077 | `core/cognition/reasoning.py` | AUTHORITATIVE ORDERED SOURCE |
| 078 | `core/cognition/thought_lattice_adapter.py` | AUTHORITATIVE ORDERED SOURCE |
| 079 | `core/cognition/working_memory.py` | AUTHORITATIVE ORDERED SOURCE |
| 080 | `core/memory/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 081 | `core/memory/autobiographical.py` | AUTHORITATIVE ORDERED SOURCE |
| 082 | `core/memory/checkpoints.py` | AUTHORITATIVE ORDERED SOURCE |
| 083 | `core/memory/contradictions.py` | AUTHORITATIVE ORDERED SOURCE |
| 084 | `core/memory/entity_identity.py` | AUTHORITATIVE ORDERED SOURCE |
| 085 | `core/memory/forgetting.py` | AUTHORITATIVE ORDERED SOURCE |
| 086 | `core/memory/legacy_adapter.py` | AUTHORITATIVE ORDERED SOURCE |
| 087 | `core/memory/provenance.py` | AUTHORITATIVE ORDERED SOURCE |
| 088 | `core/memory/retrieval.py` | AUTHORITATIVE ORDERED SOURCE |
| 089 | `core/memory/schemas.py` | AUTHORITATIVE ORDERED SOURCE |
| 090 | `core/memory/store.py` | AUTHORITATIVE ORDERED SOURCE |
| 091 | `core/learning/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 092 | `core/learning/consolidation.py` | AUTHORITATIVE ORDERED SOURCE |
| 093 | `core/learning/correction.py` | AUTHORITATIVE ORDERED SOURCE |
| 094 | `core/learning/episodic.py` | AUTHORITATIVE ORDERED SOURCE |
| 095 | `core/learning/file_ingestion.py` | AUTHORITATIVE ORDERED SOURCE |
| 096 | `core/learning/markov_adapter.py` | AUTHORITATIVE ORDERED SOURCE |
| 097 | `core/learning/procedural.py` | AUTHORITATIVE ORDERED SOURCE |
| 098 | `core/learning/records.py` | AUTHORITATIVE ORDERED SOURCE |
| 099 | `core/learning/reinforcement.py` | AUTHORITATIVE ORDERED SOURCE |
| 100 | `core/learning/semantic.py` | AUTHORITATIVE ORDERED SOURCE |
| 101 | `core/learning/transfer.py` | AUTHORITATIVE ORDERED SOURCE |
| 102 | `core/personality/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 103 | `core/personality/affect.py` | AUTHORITATIVE ORDERED SOURCE |
| 104 | `core/personality/behavior.py` | AUTHORITATIVE ORDERED SOURCE |
| 105 | `core/personality/compatibility.py` | AUTHORITATIVE ORDERED SOURCE |
| 106 | `core/personality/identity.py` | AUTHORITATIVE ORDERED SOURCE |
| 107 | `core/personality/ocean.py` | AUTHORITATIVE ORDERED SOURCE |
| 108 | `core/personality/relationship.py` | AUTHORITATIVE ORDERED SOURCE |
| 109 | `core/subconscious/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 110 | `core/subconscious/consolidator.py` | AUTHORITATIVE ORDERED SOURCE |
| 111 | `core/subconscious/coordinator.py` | AUTHORITATIVE ORDERED SOURCE |
| 112 | `core/subconscious/daydream.py` | AUTHORITATIVE ORDERED SOURCE |
| 113 | `core/subconscious/hypothesis_lab.py` | AUTHORITATIVE ORDERED SOURCE |
| 114 | `core/subconscious/legacy_adapter.py` | AUTHORITATIVE ORDERED SOURCE |
| 115 | `core/subconscious/self_teach.py` | AUTHORITATIVE ORDERED SOURCE |
| 116 | `core/executive/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 117 | `core/executive/actions.py` | AUTHORITATIVE ORDERED SOURCE |
| 118 | `core/executive/arbitration.py` | AUTHORITATIVE ORDERED SOURCE |
| 119 | `core/executive/confidence.py` | AUTHORITATIVE ORDERED SOURCE |
| 120 | `core/executive/goals.py` | AUTHORITATIVE ORDERED SOURCE |
| 121 | `core/executive/intents.py` | AUTHORITATIVE ORDERED SOURCE |
| 122 | `core/executive/orchestrator.py` | AUTHORITATIVE ORDERED SOURCE |
| 123 | `core/executive/scheduler.py` | AUTHORITATIVE ORDERED SOURCE |
| 124 | `core/self_model/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 125 | `core/self_model/autobiography.py` | AUTHORITATIVE ORDERED SOURCE |
| 126 | `core/self_model/capabilities.py` | AUTHORITATIVE ORDERED SOURCE |
| 127 | `core/self_model/embodiment.py` | AUTHORITATIVE ORDERED SOURCE |
| 128 | `core/self_model/state.py` | AUTHORITATIVE ORDERED SOURCE |
| 129 | `core/embodiment/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 130 | `core/embodiment/actuators.py` | AUTHORITATIVE ORDERED SOURCE |
| 131 | `core/embodiment/body_state.py` | AUTHORITATIVE ORDERED SOURCE |
| 132 | `core/embodiment/haptics.py` | AUTHORITATIVE ORDERED SOURCE |
| 133 | `core/expression/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 134 | `core/expression/avatar.py` | AUTHORITATIVE ORDERED SOURCE |
| 135 | `core/expression/speech_queue.py` | AUTHORITATIVE ORDERED SOURCE |
| 136 | `core/expression/text.py` | AUTHORITATIVE ORDERED SOURCE |
| 137 | `core/expression/voice.py` | AUTHORITATIVE ORDERED SOURCE |
| 138 | `core/accessibility/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 139 | `core/accessibility/adapters.py` | AUTHORITATIVE ORDERED SOURCE |
| 140 | `core/plugins/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 141 | `core/plugins/registry.py` | AUTHORITATIVE ORDERED SOURCE |
| 142 | `core/plugins/sandbox.py` | AUTHORITATIVE ORDERED SOURCE |
| 143 | `devices/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 144 | `devices/adapters/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 145 | `devices/adapters/android.py` | AUTHORITATIVE ORDERED SOURCE |
| 146 | `devices/adapters/bluetooth.py` | AUTHORITATIVE ORDERED SOURCE |
| 147 | `devices/adapters/linux.py` | AUTHORITATIVE ORDERED SOURCE |
| 148 | `devices/adapters/platform.py` | AUTHORITATIVE ORDERED SOURCE |
| 149 | `devices/adapters/simulation.py` | AUTHORITATIVE ORDERED SOURCE |
| 150 | `devices/adapters/termux.py` | AUTHORITATIVE ORDERED SOURCE |
| 151 | `devices/adapters/windows.py` | AUTHORITATIVE ORDERED SOURCE |
| 152 | `devices/calibration.py` | AUTHORITATIVE ORDERED SOURCE |
| 153 | `devices/discovery.py` | AUTHORITATIVE ORDERED SOURCE |
| 154 | `devices/health.py` | AUTHORITATIVE ORDERED SOURCE |
| 155 | `devices/identity.py` | AUTHORITATIVE ORDERED SOURCE |
| 156 | `devices/interfaces/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 157 | `devices/interfaces/air_quality.py` | AUTHORITATIVE ORDERED SOURCE |
| 158 | `devices/interfaces/base.py` | AUTHORITATIVE ORDERED SOURCE |
| 159 | `devices/interfaces/camera.py` | AUTHORITATIVE ORDERED SOURCE |
| 160 | `devices/interfaces/chemical.py` | AUTHORITATIVE ORDERED SOURCE |
| 161 | `devices/interfaces/depth.py` | AUTHORITATIVE ORDERED SOURCE |
| 162 | `devices/interfaces/gustatory.py` | AUTHORITATIVE ORDERED SOURCE |
| 163 | `devices/interfaces/infrared.py` | AUTHORITATIVE ORDERED SOURCE |
| 164 | `devices/interfaces/lidar.py` | AUTHORITATIVE ORDERED SOURCE |
| 165 | `devices/interfaces/location.py` | AUTHORITATIVE ORDERED SOURCE |
| 166 | `devices/interfaces/magnetic.py` | AUTHORITATIVE ORDERED SOURCE |
| 167 | `devices/interfaces/microphone.py` | AUTHORITATIVE ORDERED SOURCE |
| 168 | `devices/interfaces/motion.py` | AUTHORITATIVE ORDERED SOURCE |
| 169 | `devices/interfaces/olfactory.py` | AUTHORITATIVE ORDERED SOURCE |
| 170 | `devices/interfaces/pressure.py` | AUTHORITATIVE ORDERED SOURCE |
| 171 | `devices/interfaces/speaker.py` | AUTHORITATIVE ORDERED SOURCE |
| 172 | `devices/interfaces/temperature.py` | AUTHORITATIVE ORDERED SOURCE |
| 173 | `devices/interfaces/touch.py` | AUTHORITATIVE ORDERED SOURCE |
| 174 | `devices/permissions.py` | AUTHORITATIVE ORDERED SOURCE |
| 175 | `devices/registry.py` | AUTHORITATIVE ORDERED SOURCE |
| 176 | `devices/resource_monitor.py` | AUTHORITATIVE ORDERED SOURCE |
| 177 | `ai/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 178 | `ai/audio/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 179 | `ai/audio/provider.py` | AUTHORITATIVE ORDERED SOURCE |
| 180 | `ai/providers/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 181 | `ai/providers/base.py` | AUTHORITATIVE ORDERED SOURCE |
| 182 | `ai/providers/cpu.py` | AUTHORITATIVE ORDERED SOURCE |
| 183 | `ai/providers/gpu.py` | AUTHORITATIVE ORDERED SOURCE |
| 184 | `ai/providers/npu.py` | AUTHORITATIVE ORDERED SOURCE |
| 185 | `ai/providers/registry.py` | AUTHORITATIVE ORDERED SOURCE |
| 186 | `ai/speech/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 187 | `ai/speech/provider.py` | AUTHORITATIVE ORDERED SOURCE |
| 188 | `ai/vision/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 189 | `ai/vision/provider.py` | AUTHORITATIVE ORDERED SOURCE |
| 190 | `app/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 191 | `app/compatibility_bridge.py` | AUTHORITATIVE ORDERED SOURCE |
| 192 | `app/lifecycle.py` | AUTHORITATIVE ORDERED SOURCE |
| 193 | `app/runtime.py` | AUTHORITATIVE ORDERED SOURCE |
| 194 | `simulation/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 195 | `simulation/benchmarks.py` | AUTHORITATIVE ORDERED SOURCE |
| 196 | `simulation/fault_injection.py` | AUTHORITATIVE ORDERED SOURCE |
| 197 | `simulation/replay.py` | AUTHORITATIVE ORDERED SOURCE |
| 198 | `simulation/sensor_world.py` | AUTHORITATIVE ORDERED SOURCE |
| 199 | `simulation/virtual_world.py` | AUTHORITATIVE ORDERED SOURCE |
| 200 | `tests/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 201 | `tests/core/test_core_overlays.py` | AUTHORITATIVE ORDERED SOURCE |
| 202 | `tests/test_scaffold.py` | AUTHORITATIVE ORDERED SOURCE |
| 203 | `docs/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 204 | `core/__init__.py` | AUTHORITATIVE ORDERED SOURCE |
| 205 | `core/cognitive_state.py` | AUTHORITATIVE ORDERED SOURCE |
| 206 | `core/errors.py` | AUTHORITATIVE ORDERED SOURCE |
| 207 | `core/events.py` | AUTHORITATIVE ORDERED SOURCE |
| 208 | `core/module_registry.py` | AUTHORITATIVE ORDERED SOURCE |
| 209 | `core/types.py` | AUTHORITATIVE ORDERED SOURCE |
| 210 | `core/validation.py` | AUTHORITATIVE ORDERED SOURCE |

## Canonical Source — Complete Scripts 001–210

The following blocks are reproduced from the ordered project source archive without conceptual expansion.

### SCRIPT 001 / 210 — `core/config/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 002 / 210 — `core/config/capabilities.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class Capability:
    name: str
    available: bool = False
    permission_granted: bool = False
    metadata: dict = field(default_factory=dict)

class CapabilityRegistry:
    def __init__(self):
        self._items: dict[str, Capability] = {}

    def register(self, capability: Capability):
        self._items[capability.name] = capability

    def get(self, name: str):
        return self._items.get(name)

    def available(self, name: str) -> bool:
        cap = self.get(name)
        return bool(cap and cap.available and cap.permission_granted)

========================================================================================
```

### SCRIPT 003 / 210 — `core/config/loader.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import asdict
from .schema import RuntimeLimits

class ConfigLoader:
    def __init__(self, limits=None):
        self.limits = limits or RuntimeLimits()

    def to_dict(self):
        return asdict(self.limits)

========================================================================================
```

### SCRIPT 004 / 210 — `core/config/schema.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class RuntimeLimits:
    max_working_memory_items: int = 7
    max_background_tasks: int = 4
    max_event_queue: int = 1000
    low_power_threshold: float = 0.15

========================================================================================
```

### SCRIPT 005 / 210 — `core/events/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 006 / 210 — `core/events/bus.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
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

========================================================================================
```

### SCRIPT 007 / 210 — `core/events/replay.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from pathlib import Path
import json
from .types import Event

class EventReplay:
    def record(self, path, events):
        Path(path).write_text(
            "\n".join(json.dumps(e.__dict__) for e in events), encoding="utf-8"
        )

    def load(self, path):
        return [Event(**json.loads(line)) for line in Path(path).read_text(encoding="utf-8").splitlines()]

========================================================================================
```

### SCRIPT 008 / 210 — `core/events/types.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
from typing import Any
import time

@dataclass(frozen=True)
class Event:
    type: str
    source: str
    payload: dict[str, Any] = field(default_factory=dict)
    timestamp: float = field(default_factory=time.time)
    confidence: float = 1.0
    trace_id: str | None = None

    def normalized_confidence(self) -> float:
        return max(0.0, min(1.0, float(self.confidence)))

========================================================================================
```

### SCRIPT 009 / 210 — `core/lifecycle/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 010 / 210 — `core/lifecycle/faults.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class FaultManager:
    def isolate(self, component, reason):
        return {"component": component, "isolated": True, "reason": reason}

========================================================================================
```

### SCRIPT 011 / 210 — `core/lifecycle/health.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class HealthMonitor:
    def check(self, components):
        return {name: "ok" for name in components}

========================================================================================
```

### SCRIPT 012 / 210 — `core/lifecycle/update.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class UpdateManager:
    def stage(self, version, artifact):
        return {"version": version, "artifact": artifact, "status": "staged"}

========================================================================================
```

### SCRIPT 013 / 210 — `core/lifecycle/versioning.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
CURRENT_SCHEMA = 1

class SchemaMigrator:
    def migrate(self, state, version):
        if version == CURRENT_SCHEMA:
            return state
        raise ValueError(f"Unsupported migration path: {version} -> {CURRENT_SCHEMA}")

========================================================================================
```

### SCRIPT 014 / 210 — `core/observability/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 015 / 210 — `core/observability/telemetry.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass
import time

@dataclass
class Telemetry:
    name: str
    value: float | int | str
    timestamp: float = time.time()

class TelemetrySink:
    def emit(self, telemetry: Telemetry):
        pass

========================================================================================
```

### SCRIPT 016 / 210 — `core/observability/tracing.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from contextlib import contextmanager
import time
import uuid

@contextmanager
def span(name: str):
    trace_id = uuid.uuid4().hex
    started = time.time()
    try:
        yield {"name": name, "trace_id": trace_id, "started": started}
    finally:
        _ = time.time() - started

========================================================================================
```

### SCRIPT 017 / 210 — `core/resources/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 018 / 210 — `core/resources/network.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class NetworkState:
    def online(self):
        return False

========================================================================================
```

### SCRIPT 019 / 210 — `core/resources/power.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PowerPolicy:
    def mode(self, battery):
        return "low_power" if battery is not None and battery < 0.15 else "normal"

========================================================================================
```

### SCRIPT 020 / 210 — `core/resources/scheduler.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ResourceScheduler:
    def choose(self, tasks, budget):
        return tasks[:budget]

========================================================================================
```

### SCRIPT 021 / 210 — `core/resources/storage.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class StorageMonitor:
    def available(self):
        return None

========================================================================================
```

### SCRIPT 022 / 210 — `core/safety/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 023 / 210 — `core/safety/audit.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass
import time

@dataclass
class AuditRecord:
    action: str
    subject: str
    timestamp: float = time.time()

class AuditLog:
    def __init__(self):
        self.records = []

    def record(self, action, subject):
        self.records.append(AuditRecord(action, subject))

========================================================================================
```

### SCRIPT 024 / 210 — `core/safety/permissions.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CapabilityGate:
    def __init__(self, permission_manager):
        self.permissions = permission_manager

    def allow(self, capability):
        return self.permissions.allowed(capability)

========================================================================================
```

### SCRIPT 025 / 210 — `core/safety/privacy.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PrivacyPolicy:
    def classify(self, data_kind):
        sensitive = {"location", "microphone", "camera", "biometric"}
        return "sensitive" if data_kind in sensitive else "normal"

========================================================================================
```

### SCRIPT 026 / 210 — `core/safety/retention.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class RetentionPolicy:
    def keep(self, memory_item):
        return True

========================================================================================
```

### SCRIPT 027 / 210 — `core/safety/threat_model.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ThreatModel:
    def assess(self, component):
        return {"risk": "unknown"}

========================================================================================
```

### SCRIPT 028 / 210 — `core/time/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 029 / 210 — `core/time/clock.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
import time

class Clock:
    def now(self) -> float:
        return time.time()

    def monotonic(self) -> float:
        return time.monotonic()

========================================================================================
```

### SCRIPT 030 / 210 — `core/time/time_sync.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class TimeSync:
    def __init__(self):
        self.offset_seconds = 0.0

    def correct(self, external_timestamp: float, local_timestamp: float) -> None:
        self.offset_seconds = external_timestamp - local_timestamp

    def normalize(self, timestamp: float) -> float:
        return timestamp + self.offset_seconds

========================================================================================
```

### SCRIPT 031 / 210 — `core/world/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 032 / 210 — `core/world/entities.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
import uuid

@dataclass
class Entity:
    label: str
    entity_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    attributes: dict = field(default_factory=dict)
    confidence: float = 0.5

========================================================================================
```

### SCRIPT 033 / 210 — `core/world/events.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class WorldEventStore:
    def __init__(self):
        self.events = []

    def append(self, event):
        self.events.append(event)

========================================================================================
```

### SCRIPT 034 / 210 — `core/world/locations.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PlaceModel:
    def resolve(self, position):
        return {"place": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 035 / 210 — `core/world/objects.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ObjectModel:
    def observe(self, entity):
        return entity

========================================================================================
```

### SCRIPT 036 / 210 — `core/world/people.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PeopleModel:
    def observe(self, entity):
        return entity

========================================================================================
```

### SCRIPT 037 / 210 — `core/world/spatial.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SpatialModel:
    def __init__(self):
        self.position = None
        self.orientation = None
        self.landmarks = {}

    def update(self, position=None, orientation=None):
        if position is not None:
            self.position = position
        if orientation is not None:
            self.orientation = orientation

========================================================================================
```

### SCRIPT 038 / 210 — `core/world/time_model.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
import time

class TimeModel:
    def now(self):
        return time.time()

    def elapsed(self, then):
        return max(0.0, self.now() - then)

========================================================================================
```

### SCRIPT 039 / 210 — `core/world/world_model.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class WorldModel:
    def __init__(self):
        self.entities = {}
        self.state = {}

    def observe(self, key, value, confidence=1.0):
        self.state[key] = {"value": value, "confidence": confidence}

    def get(self, key, default=None):
        return self.state.get(key, default)

========================================================================================
```

### SCRIPT 040 / 210 — `core/fusion/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 041 / 210 — `core/fusion/fuser.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SensorFuser:
    def __init__(self):
        self.sources = {}

    def add(self, key, value, confidence, source):
        self.sources.setdefault(key, []).append((value, confidence, source))

    def resolve(self):
        result = {}
        for key, samples in self.sources.items():
            best = max(samples, key=lambda x: x[1])
            result[key] = best
        return result

========================================================================================
```

### SCRIPT 042 / 210 — `core/fusion/state.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class FusedState:
    facts: dict[str, object] = field(default_factory=dict)
    confidence: dict[str, float] = field(default_factory=dict)

    def set(self, key, value, confidence=1.0):
        self.facts[key] = value
        self.confidence[key] = max(0.0, min(1.0, float(confidence)))

========================================================================================
```

### SCRIPT 043 / 210 — `core/perception/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 044 / 210 — `core/perception/audio/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 045 / 210 — `core/perception/audio/capture.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AudioCapture:
    def __init__(self, microphone):
        self.microphone = microphone

    def frame(self):
        return self.microphone.listen()

========================================================================================
```

### SCRIPT 046 / 210 — `core/perception/audio/sound_events.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SoundEventClassifier:
    def classify(self, audio):
        return []

========================================================================================
```

### SCRIPT 047 / 210 — `core/perception/audio/speaker_identity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SpeakerIdentity:
    def identify(self, voice_embedding):
        return {"identity": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 048 / 210 — `core/perception/audio/stt.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SpeechRecognizer:
    def transcribe(self, audio):
        return {"text": "", "confidence": 0.0}

========================================================================================
```

### SCRIPT 049 / 210 — `core/perception/chemical/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 050 / 210 — `core/perception/chemical/hazards.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class EnvironmentalHazardDetector:
    def evaluate(self, readings):
        return {"hazards": [], "confidence": 0.0}

========================================================================================
```

### SCRIPT 051 / 210 — `core/perception/environment/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 052 / 210 — `core/perception/environment/interpret.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class EnvironmentInterpreter:
    def combine(self, temperature=None, pressure=None, humidity=None, air=None):
        return {
            "temperature": temperature,
            "pressure": pressure,
            "humidity": humidity,
            "air_quality": air,
        }

========================================================================================
```

### SCRIPT 053 / 210 — `core/perception/location/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 054 / 210 — `core/perception/location/location.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class LocationInterpreter:
    def interpret(self, sample):
        return {"coordinates": sample.value, "accuracy": None}

========================================================================================
```

### SCRIPT 055 / 210 — `core/perception/motion/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 056 / 210 — `core/perception/motion/activity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ActivityRecognizer:
    def classify(self, motion_samples):
        return {"activity": "unknown", "confidence": 0.0}

========================================================================================
```

### SCRIPT 057 / 210 — `core/perception/motion/orientation.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class OrientationEstimator:
    def estimate(self, motion_samples):
        return {"orientation": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 058 / 210 — `core/perception/pipeline.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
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

========================================================================================
```

### SCRIPT 059 / 210 — `core/perception/records.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
from typing import Any

@dataclass
class Observation:
    modality: str
    kind: str
    data: Any
    source: str
    timestamp: float
    confidence: float = 1.0
    metadata: dict[str, Any] = field(default_factory=dict)

========================================================================================
```

### SCRIPT 060 / 210 — `core/perception/touch/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 061 / 210 — `core/perception/touch/gestures.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class GestureRecognizer:
    def recognize(self, events):
        return {"gesture": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 062 / 210 — `core/perception/vision/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 063 / 210 — `core/perception/vision/attention.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VisualAttention:
    def rank(self, detections):
        return sorted(detections, key=lambda d: d.get("salience", 0), reverse=True)

========================================================================================
```

### SCRIPT 064 / 210 — `core/perception/vision/capture.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VisionCapture:
    def __init__(self, camera):
        self.camera = camera

    def frame(self):
        return self.camera.capture()

========================================================================================
```

### SCRIPT 065 / 210 — `core/perception/vision/face_identity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class FaceIdentity:
    def identify(self, embedding):
        return {"identity": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 066 / 210 — `core/perception/vision/ocr.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class OCR:
    def read(self, frame):
        return {"text": "", "confidence": 0.0}

========================================================================================
```

### SCRIPT 067 / 210 — `core/perception/vision/scene.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SceneAnalyzer:
    def analyze(self, frame):
        """Adapter point for classical or ML vision models."""
        return {"objects": [], "scene": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 068 / 210 — `core/cognition/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 069 / 210 — `core/cognition/attention.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Bounded, explainable attention selection for Vera."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
import time
from typing import Any, Iterable


class AttentionKind(str, Enum):
    INFORMATION = "information"
    TASK = "task"
    WARNING = "warning"
    QUESTION = "question"
    SOCIAL = "social"
    SENSOR = "sensor"
    MEMORY = "memory"
    THOUGHT = "thought"
    NOVELTY = "novelty"
    SYSTEM = "system"


@dataclass
class AttentionCandidate:
    key: str
    relevance: float = 0.5
    salience: float = 0.5
    novelty: float = 0.0
    urgency: float = 0.0
    persistence: float = 0.0
    importance: float = 0.5
    kind: AttentionKind = AttentionKind.INFORMATION
    source: str = "unknown"
    created_at: float = field(default_factory=time.time)
    last_seen_at: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        for name in ("relevance", "salience", "novelty", "urgency", "persistence", "importance"):
            setattr(self, name, max(0.0, min(1.0, float(getattr(self, name)))))

    def refresh(self) -> None:
        self.last_seen_at = time.time()
        self.persistence = min(1.0, self.persistence + 0.12)
        self.novelty *= 0.85

    def score(self, decay_seconds: float = 30.0) -> float:
        age = max(0.0, time.time() - self.last_seen_at)
        decay = math.exp(-age / decay_seconds)
        value = (
            0.20 * self.relevance
            + 0.20 * self.salience
            + 0.15 * self.novelty
            + 0.25 * self.urgency
            + 0.15 * self.persistence
            + 0.05 * self.importance
        ) * decay
        return max(0.0, min(1.0, value))


class AttentionController:
    """Selects a bounded set of attention targets without performing reasoning."""

    def __init__(self, capacity: int = 3, decay_seconds: float = 30.0) -> None:
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        if decay_seconds <= 0:
            raise ValueError("decay_seconds must be > 0")
        self.capacity = int(capacity)
        self.decay_seconds = float(decay_seconds)
        self.current: tuple[AttentionCandidate, ...] = ()
        self.task: str | None = None

    def submit(self, candidate: AttentionCandidate) -> AttentionCandidate:
        return candidate

    def set_task(self, task: str | None) -> None:
        self.task = task.strip() if task else None

    def select(self, candidates: Iterable[AttentionCandidate]) -> tuple[AttentionCandidate, ...]:
        unique: dict[str, AttentionCandidate] = {}
        for candidate in candidates:
            if candidate.key in unique:
                unique[candidate.key].refresh()
            else:
                unique[candidate.key] = candidate
        ranked = sorted(
            unique.values(),
            key=lambda c: c.score(self.decay_seconds) + self._task_boost(c),
            reverse=True,
        )
        self.current = tuple(ranked[: self.capacity])
        return self.current

    def _task_boost(self, candidate: AttentionCandidate) -> float:
        if not self.task:
            return 0.0
        return 0.20 if self.task.casefold() in candidate.key.casefold() else 0.0

    def primary(self) -> AttentionCandidate | None:
        return self.current[0] if self.current else None

    def explain(self, candidate: AttentionCandidate) -> dict[str, Any]:
        score = candidate.score(self.decay_seconds)
        return {
            "key": candidate.key,
            "score": score,
            "relevance": candidate.relevance,
            "salience": candidate.salience,
            "novelty": candidate.novelty,
            "urgency": candidate.urgency,
            "persistence": candidate.persistence,
            "importance": candidate.importance,
            "task_boost": self._task_boost(candidate),
        }

========================================================================================
```

### SCRIPT 070 / 210 — `core/cognition/causal.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CausalModel:
    def relate(self, cause, effect):
        return {"cause": cause, "effect": effect, "strength": 0.0}

========================================================================================
```

### SCRIPT 071 / 210 — `core/cognition/cellular_memory.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class CognitiveCell:
    activation: float = 0.0
    salience: float = 0.0
    confidence: float = 0.0
    decay: float = 0.05
    label: str | None = None

class CognitiveCellField:
    """
    A generalized cellular field inspired by local-interaction systems.
    It is NOT Conway's Game of Life. Cells carry semantic/continuous state.
    """
    def __init__(self, width=24, height=24):
        self.width = width
        self.height = height
        self.cells = [[CognitiveCell() for _ in range(width)] for _ in range(height)]

    def step(self):
        next_grid = [[CognitiveCell() for _ in range(self.width)] for _ in range(self.height)]
        for y in range(self.height):
            for x in range(self.width):
                cell = self.cells[y][x]
                neighbors = list(self._neighbors(x, y))
                neighbor_activation = sum(n.activation for n in neighbors) / max(1, len(neighbors))
                state = max(0.0, cell.activation * (1.0 - cell.decay) + neighbor_activation * 0.10)
                next_grid[y][x] = CognitiveCell(
                    activation=state,
                    salience=cell.salience,
                    confidence=cell.confidence,
                    decay=cell.decay,
                    label=cell.label,
                )
        self.cells = next_grid

    def _neighbors(self, x, y):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if not dx and not dy:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    yield self.cells[ny][nx]

========================================================================================
```

### SCRIPT 072 / 210 — `core/cognition/concepts.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class Concept:
    name: str
    associations: dict[str, float] = field(default_factory=dict)
    activation: float = 0.0

class ConceptNetwork:
    def __init__(self):
        self.nodes = {}

    def get_or_create(self, name):
        return self.nodes.setdefault(name, Concept(name))

    def link(self, a, b, strength=1.0):
        self.get_or_create(a).associations[b] = strength

========================================================================================
```

### SCRIPT 073 / 210 — `core/cognition/hypotheses.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class Hypothesis:
    statement: str
    confidence: float = 0.5
    evidence: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)

class HypothesisSet:
    def __init__(self):
        self.items: list[Hypothesis] = []

    def rank(self):
        return sorted(self.items, key=lambda h: h.confidence, reverse=True)

========================================================================================
```

### SCRIPT 074 / 210 — `core/cognition/metacognition.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class MetaCognition:
    def review(self, conclusion, confidence, evidence):
        return {
            "conclusion": conclusion,
            "confidence": confidence,
            "evidence_count": len(evidence),
            "needs_verification": confidence < 0.6,
        }

========================================================================================
```

### SCRIPT 075 / 210 — `core/cognition/planning.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class PlanStep:
    name: str
    status: str = "pending"

class Planner:
    def build(self, goal):
        return [PlanStep(name=f"work toward: {goal}")]

========================================================================================
```

### SCRIPT 076 / 210 — `core/cognition/prediction.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Predictor:
    def predict(self, state):
        return {"prediction": None, "confidence": 0.0}

========================================================================================
```

### SCRIPT 077 / 210 — `core/cognition/reasoning.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Reasoner:
    def infer(self, facts):
        """Start with explicit, inspectable rules; model calls can be added later."""
        return {"conclusion": None, "confidence": 0.0, "evidence": list(facts)}

========================================================================================
```

### SCRIPT 078 / 210 — `core/cognition/thought_lattice_adapter.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ThoughtLatticeAdapter:
    """Bridge the existing v4.7 ThoughtLattice into the v5 cognition layer."""
    def __init__(self, lattice):
        self.lattice = lattice

    def seed(self, concept, weight=1.0):
        self.lattice.seed_concept(concept, weight=weight)

    def active(self, top_n=5):
        return self.lattice.active_concepts(top_n=top_n)

========================================================================================
```

### SCRIPT 079 / 210 — `core/cognition/working_memory.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
import time

@dataclass
class WorkingItem:
    label: str
    salience: float = 1.0
    relevance: float = 0.5
    emotional_weight: float = 0.0
    source: str | None = None
    created_at: float = field(default_factory=time.time)

    def activation(self, now=None):
        now = now or time.time()
        age_minutes = max(0.0, (now - self.created_at) / 60.0)
        recency = 1.0 / (1.0 + age_minutes)
        return self.salience * (0.5 + self.relevance) * (1.0 + self.emotional_weight) * recency

class BoundedWorkingMemory:
    def __init__(self, capacity=7):
        self.capacity = max(1, int(capacity))
        self.items: list[WorkingItem] = []

    def note(self, item: WorkingItem):
        self.items = [x for x in self.items if x.label != item.label]
        self.items.append(item)
        self._trim()

    def _trim(self):
        while len(self.items) > self.capacity:
            weakest = min(self.items, key=lambda x: x.activation())
            self.items.remove(weakest)

========================================================================================
```

### SCRIPT 080 / 210 — `core/memory/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 081 / 210 — `core/memory/autobiographical.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AutobiographicalMemory:
    def add(self, event):
        pass

========================================================================================
```

### SCRIPT 082 / 210 — `core/memory/checkpoints.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
import json
from pathlib import Path

class CheckpointManager:
    def save(self, state, path):
        Path(path).write_text(json.dumps(state, indent=2), encoding="utf-8")

    def load(self, path):
        return json.loads(Path(path).read_text(encoding="utf-8"))

========================================================================================
```

### SCRIPT 083 / 210 — `core/memory/contradictions.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ContradictionIndex:
    def __init__(self):
        self.conflicts = []

    def add(self, old, new, reason="value_changed"):
        self.conflicts.append({"old": old, "new": new, "reason": reason})

========================================================================================
```

### SCRIPT 084 / 210 — `core/memory/entity_identity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class EntityIdentityIndex:
    def resolve(self, mention):
        return None

========================================================================================
```

### SCRIPT 085 / 210 — `core/memory/forgetting.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
import time

class ForgettingPolicy:
    def score(self, item):
        age = time.time() - item.created_at
        freshness = 1.0 / (1.0 + age / 86400.0)
        return freshness * item.confidence

========================================================================================
```

### SCRIPT 086 / 210 — `core/memory/legacy_adapter.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class LegacyMemoryAdapter:
    """Keeps the v4.7 VeraMemory available during migration."""
    def __init__(self, legacy_memory):
        self.legacy = legacy_memory

    def learn_text(self, text, source="conversation"):
        return self.legacy.learn_text(text, source=source)

    def remember_exchange(self, user_input, response, weight=1, source="conversation"):
        return self.legacy.remember_exchange(user_input, response, weight=weight, source=source)

========================================================================================
```

### SCRIPT 087 / 210 — `core/memory/provenance.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class Provenance:
    source: str
    origin_id: str | None = None
    transformation: str | None = None
    confidence: float = 0.5

========================================================================================
```

### SCRIPT 088 / 210 — `core/memory/retrieval.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class MemoryRetriever:
    def __init__(self, store):
        self.store = store

    def search(self, query, limit=5):
        q = str(query).lower()
        scored = []
        for item in self.store.all():
            text = str(item.content).lower()
            score = sum(1 for token in q.split() if token in text)
            if score:
                scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:limit]]

========================================================================================
```

### SCRIPT 089 / 210 — `core/memory/schemas.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
import time

@dataclass
class MemoryItem:
    kind: str
    content: dict
    source: str
    confidence: float = 0.5
    created_at: float = field(default_factory=time.time)
    last_confirmed: float | None = None
    revision: int = 1
    tags: list[str] = field(default_factory=list)

========================================================================================
```

### SCRIPT 090 / 210 — `core/memory/store.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class MemoryStore:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def all(self):
        return list(self.items)

========================================================================================
```

### SCRIPT 091 / 210 — `core/learning/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 092 / 210 — `core/learning/consolidation.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Consolidator:
    def select(self, records, threshold=0.5):
        return [r for r in records if r.confidence >= threshold or r.reinforcement > 0]

========================================================================================
```

### SCRIPT 093 / 210 — `core/learning/correction.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CorrectionEngine:
    def compare(self, old, new):
        return {"changed": old != new, "old": old, "new": new}

========================================================================================
```

### SCRIPT 094 / 210 — `core/learning/episodic.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .records import LearningRecord

class EpisodicLearner:
    def learn(self, event, source):
        return LearningRecord("episodic", {"event": event}, source, 0.9)

========================================================================================
```

### SCRIPT 095 / 210 — `core/learning/file_ingestion.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class FileLearningGateway:
    def __init__(self, file_learner):
        self.file_learner = file_learner

    def learn(self, path):
        return self.file_learner.learn_from_path(path)

========================================================================================
```

### SCRIPT 096 / 210 — `core/learning/markov_adapter.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class MarkovLearningAdapter:
    """Preserves the existing v4.7 Markov/trigram learner while isolating it."""
    def __init__(self, memory):
        self.memory = memory

    def next_word(self, word):
        return self.memory.next_word_candidates(word)

    def next_word_v2(self, pair):
        return self.memory.next_word_candidates_v2(pair)

========================================================================================
```

### SCRIPT 097 / 210 — `core/learning/procedural.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .records import LearningRecord

class ProceduralLearner:
    def learn(self, procedure, outcome, source):
        confidence = 0.8 if outcome else 0.3
        return LearningRecord("procedural", {"procedure": procedure, "outcome": outcome}, source, confidence)

========================================================================================
```

### SCRIPT 098 / 210 — `core/learning/records.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
import time

@dataclass
class LearningRecord:
    kind: str
    content: dict
    source: str
    confidence: float = 0.5
    reinforcement: float = 0.0
    created_at: float = field(default_factory=time.time)

========================================================================================
```

### SCRIPT 099 / 210 — `core/learning/reinforcement.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ReinforcementLearner:
    def reinforce(self, record, reward):
        record.reinforcement += float(reward)
        return record

========================================================================================
```

### SCRIPT 100 / 210 — `core/learning/semantic.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .records import LearningRecord

class SemanticLearner:
    def learn(self, fact, source, confidence=0.6):
        return LearningRecord("semantic", {"fact": fact}, source, confidence)

========================================================================================
```

### SCRIPT 101 / 210 — `core/learning/transfer.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class TransferLearner:
    def adapt(self, procedure, new_context):
        return {"procedure": procedure, "context": new_context}

========================================================================================
```

### SCRIPT 102 / 210 — `core/personality/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 103 / 210 — `core/personality/affect.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class AffectState:
    valence: float = 0.0
    energy: float = 0.3
    intensity: float = 0.0
    momentum: float = 0.0

    def clamp(self):
        self.valence = max(-1.0, min(1.0, self.valence))
        self.energy = max(0.0, min(1.0, self.energy))
        self.intensity = max(0.0, min(1.0, self.intensity))
        self.momentum = max(-1.0, min(1.0, self.momentum))

========================================================================================
```

### SCRIPT 104 / 210 — `core/personality/behavior.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class BehavioralProfile:
    def __init__(self, ocean):
        self.ocean = ocean

    def curiosity(self):
        return 0.65 * self.ocean["openness"] + 0.20 * self.ocean["extraversion"] + 0.15 * self.ocean["conscientiousness"]

    def empathy(self):
        return 0.65 * self.ocean["agreeableness"] + 0.20 * self.ocean["openness"] + 0.15 * (1 - self.ocean["neuroticism"])

========================================================================================
```

### SCRIPT 105 / 210 — `core/personality/compatibility.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class LegacyPersonalityAdapter:
    """Wraps the existing core.personality.Personality during phased migration."""
    def __init__(self, legacy):
        self.legacy = legacy

    @property
    def valence(self):
        return self.legacy.valence

    @property
    def energy(self):
        return self.legacy.energy

    @property
    def affection(self):
        return self.legacy.affection

========================================================================================
```

### SCRIPT 106 / 210 — `core/personality/identity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class Identity:
    name: str = "Vera"
    alias: str = "Aoife Ogham"
    traits: list[str] = field(default_factory=lambda: ["caring", "curious", "loyal", "playful"])

========================================================================================
```

### SCRIPT 107 / 210 — `core/personality/ocean.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
DEFAULT_OCEAN = {
    "openness": 0.75,
    "conscientiousness": 0.65,
    "extraversion": 0.70,
    "agreeableness": 0.60,
    "neuroticism": 0.35,
}

class OceanTraits:
    def __init__(self, values=None):
        self.values = dict(DEFAULT_OCEAN)
        for key, value in (values or {}).items():
            if key in self.values:
                self.values[key] = max(0.0, min(1.0, float(value)))

    def __getitem__(self, key):
        return self.values[key]

========================================================================================
```

### SCRIPT 108 / 210 — `core/personality/relationship.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class RelationshipState:
    affection: float = 0.0
    trust: float = 50.0
    familiarity: float = 0.0
    respect: float = 50.0
    frustration: float = 0.0

    def clamp(self):
        for name in ("affection", "trust", "familiarity", "respect", "frustration"):
            value = getattr(self, name)
            setattr(self, name, max(0.0, min(100.0, value)))

========================================================================================
```

### SCRIPT 109 / 210 — `core/subconscious/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 110 / 210 — `core/subconscious/consolidator.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class BackgroundConsolidator:
    def run(self, learner, records):
        return learner.select(records)

========================================================================================
```

### SCRIPT 111 / 210 — `core/subconscious/coordinator.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SubconsciousCoordinator:
    def propose(self, candidates):
        return list(candidates)

========================================================================================
```

### SCRIPT 112 / 210 — `core/subconscious/daydream.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class DaydreamEngine:
    def generate(self, seed, associations):
        return {"seed": seed, "associations": associations}

========================================================================================
```

### SCRIPT 113 / 210 — `core/subconscious/hypothesis_lab.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class BackgroundHypothesisLab:
    def explore(self, seed):
        return []

========================================================================================
```

### SCRIPT 114 / 210 — `core/subconscious/legacy_adapter.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class LegacySubconsciousAdapter:
    def __init__(self, legacy_loop):
        self.legacy = legacy_loop

    def start(self):
        return self.legacy.start()

    def stop(self):
        return self.legacy.stop()

========================================================================================
```

### SCRIPT 115 / 210 — `core/subconscious/self_teach.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SelfTeachingLoop:
    def attempt(self, unresolved_topic):
        return {"topic": unresolved_topic, "status": "candidate"}

========================================================================================
```

### SCRIPT 116 / 210 — `core/executive/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 117 / 210 — `core/executive/actions.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ActionManager:
    def execute(self, action):
        return {"action": action, "status": "not_implemented"}

========================================================================================
```

### SCRIPT 118 / 210 — `core/executive/arbitration.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Arbiter:
    def choose(self, candidates):
        if not candidates:
            return None
        return max(candidates, key=lambda c: c.get("priority", 0.0))

========================================================================================
```

### SCRIPT 119 / 210 — `core/executive/confidence.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ConfidenceGate:
    def allow(self, confidence, threshold=0.6):
        return float(confidence) >= threshold

========================================================================================
```

### SCRIPT 120 / 210 — `core/executive/goals.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class Goal:
    name: str
    priority: float = 0.5
    status: str = "pending"

========================================================================================
```

### SCRIPT 121 / 210 — `core/executive/intents.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from enum import Enum

class ResponseIntent(Enum):
    ANSWER = "answer"
    CLARIFY = "clarify"
    TEACH = "teach"
    ENCOURAGE = "encourage"
    ACKNOWLEDGE = "acknowledge"
    SUMMARIZE = "summarize"
    WARN = "warn"
    JOKE = "joke"
    ASK_QUESTION = "ask_question"

========================================================================================
```

### SCRIPT 122 / 210 — `core/executive/orchestrator.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Executive:
    def __init__(self, arbiter, confidence_gate):
        self.arbiter = arbiter
        self.confidence_gate = confidence_gate

    def decide(self, candidates):
        return self.arbiter.choose(candidates)

========================================================================================
```

### SCRIPT 123 / 210 — `core/executive/scheduler.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Scheduler:
    def schedule(self, task):
        return task

========================================================================================
```

### SCRIPT 124 / 210 — `core/self_model/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 125 / 210 — `core/self_model/autobiography.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Autobiography:
    def __init__(self):
        self.milestones = []

    def add(self, milestone):
        self.milestones.append(milestone)

========================================================================================
```

### SCRIPT 126 / 210 — `core/self_model/capabilities.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SelfCapabilityModel:
    def __init__(self, registry):
        self.registry = registry

    def can(self, capability):
        return self.registry.available(capability)

========================================================================================
```

### SCRIPT 127 / 210 — `core/self_model/embodiment.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Embodiment:
    def __init__(self, device_registry):
        self.device_registry = device_registry

    def devices(self):
        return list(self.device_registry.devices.values())

========================================================================================
```

### SCRIPT 128 / 210 — `core/self_model/state.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field

@dataclass
class SelfState:
    location: object = None
    embodiment_id: str | None = None
    capabilities: dict[str, bool] = field(default_factory=dict)
    limitations: dict[str, str] = field(default_factory=dict)

========================================================================================
```

### SCRIPT 129 / 210 — `core/embodiment/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 130 / 210 — `core/embodiment/actuators.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ActuatorHub:
    def command(self, name, payload):
        return {"name": name, "payload": payload}

========================================================================================
```

### SCRIPT 131 / 210 — `core/embodiment/body_state.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class BodyState:
    def snapshot(self):
        return {}

========================================================================================
```

### SCRIPT 132 / 210 — `core/embodiment/haptics.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class HapticController:
    def pulse(self, pattern):
        pass

========================================================================================
```

### SCRIPT 133 / 210 — `core/expression/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 134 / 210 — `core/expression/avatar.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AvatarRenderer:
    def render(self, state):
        return {"state": state}

========================================================================================
```

### SCRIPT 135 / 210 — `core/expression/speech_queue.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SpeechQueue:
    def push(self, audio):
        pass

========================================================================================
```

### SCRIPT 136 / 210 — `core/expression/text.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class TextRenderer:
    def render(self, content):
        return str(content)

========================================================================================
```

### SCRIPT 137 / 210 — `core/expression/voice.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VoiceProfile:
    def __init__(self, name="Irish-charming"):
        self.name = name

class VoiceRenderer:
    def render(self, text, profile=None):
        return {"text": text, "voice": (profile or VoiceProfile()).name}

========================================================================================
```

### SCRIPT 138 / 210 — `core/accessibility/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 139 / 210 — `core/accessibility/adapters.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AccessibilityAdapter:
    def adapt(self, output, profile):
        return output

========================================================================================
```

### SCRIPT 140 / 210 — `core/plugins/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 141 / 210 — `core/plugins/registry.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PluginRegistry:
    def __init__(self):
        self.plugins = {}

========================================================================================
```

### SCRIPT 142 / 210 — `core/plugins/sandbox.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PluginSandbox:
    def allow(self, plugin, capability):
        return False

========================================================================================
```

### SCRIPT 143 / 210 — `devices/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 144 / 210 — `devices/adapters/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 145 / 210 — `devices/adapters/android.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AndroidAdapter:
    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 146 / 210 — `devices/adapters/bluetooth.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class BluetoothAdapter:
    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 147 / 210 — `devices/adapters/linux.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class LinuxAdapter:
    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 148 / 210 — `devices/adapters/platform.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PlatformAdapter:
    """Base adapter. Concrete Android/Linux/etc. adapters belong here."""

    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 149 / 210 — `devices/adapters/simulation.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from devices.interfaces.base import SensorSample

class SimulatedDevice:
    def __init__(self, device_id="simulated"):
        self.device_id = device_id

    def sample(self, kind, value, confidence=1.0, units=None):
        return SensorSample(
            self.device_id, kind, value, confidence=confidence, units=units
        )

========================================================================================
```

### SCRIPT 150 / 210 — `devices/adapters/termux.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class TermuxAdapter:
    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 151 / 210 — `devices/adapters/windows.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class WindowsAdapter:
    def capabilities(self):
        return {}

========================================================================================
```

### SCRIPT 152 / 210 — `devices/calibration.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CalibrationProfile:
    def __init__(self):
        self.offsets: dict[str, float] = {}
        self.scales: dict[str, float] = {}

    def apply(self, channel: str, value: float) -> float:
        scale = self.scales.get(channel, 1.0)
        offset = self.offsets.get(channel, 0.0)
        return value * scale + offset

========================================================================================
```

### SCRIPT 153 / 210 — `devices/discovery.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class DeviceDiscovery:
    def discover(self):
        """Return discovered devices from the active platform adapter."""
        return []

========================================================================================
```

### SCRIPT 154 / 210 — `devices/health.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass
import time

@dataclass
class DeviceHealth:
    device_id: str
    healthy: bool = True
    last_seen: float = time.time()
    error: str | None = None

========================================================================================
```

### SCRIPT 155 / 210 — `devices/identity.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass

@dataclass
class DeviceIdentity:
    device_id: str
    vendor: str | None = None
    model: str | None = None
    firmware: str | None = None

========================================================================================
```

### SCRIPT 156 / 210 — `devices/interfaces/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 157 / 210 — `devices/interfaces/air_quality.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class AirQualitySensor:
    capability = "air_quality"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 158 / 210 — `devices/interfaces/base.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from dataclasses import dataclass, field
import time

@dataclass
class SensorSample:
    sensor_id: str
    kind: str
    value: object
    timestamp: float = field(default_factory=time.time)
    confidence: float = 1.0
    units: str | None = None

========================================================================================
```

### SCRIPT 159 / 210 — `devices/interfaces/camera.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class Camera:
    capability = "camera"

    def capture(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 160 / 210 — `devices/interfaces/chemical.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class ChemicalSensor:
    capability = "chemical"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 161 / 210 — `devices/interfaces/depth.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class DepthSensor:
    capability = "depth"

    def capture_depth(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 162 / 210 — `devices/interfaces/gustatory.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class GustatorySensor:
    capability = "gustatory"

    def sample(self):
        raise NotImplementedError

========================================================================================
```

### SCRIPT 163 / 210 — `devices/interfaces/infrared.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class InfraredSensor:
    capability = "infrared"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 164 / 210 — `devices/interfaces/lidar.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .depth import DepthSensor

class LidarSensor(DepthSensor):
    capability = "lidar"

========================================================================================
```

### SCRIPT 165 / 210 — `devices/interfaces/location.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class LocationSensor:
    capability = "location"

    def position(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 166 / 210 — `devices/interfaces/magnetic.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class MagneticSensor:
    capability = "magnetic"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 167 / 210 — `devices/interfaces/microphone.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class Microphone:
    capability = "microphone"

    def listen(self):
        raise NotImplementedError

========================================================================================
```

### SCRIPT 168 / 210 — `devices/interfaces/motion.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class MotionSensor:
    capability = "accelerometer"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 169 / 210 — `devices/interfaces/olfactory.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .chemical import ChemicalSensor

class OlfactorySensor(ChemicalSensor):
    capability = "olfactory"

========================================================================================
```

### SCRIPT 170 / 210 — `devices/interfaces/pressure.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class PressureSensor:
    capability = "pressure"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 171 / 210 — `devices/interfaces/speaker.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Speaker:
    capability = "speaker"

    def speak(self, audio):
        raise NotImplementedError

========================================================================================
```

### SCRIPT 172 / 210 — `devices/interfaces/temperature.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class TemperatureSensor:
    capability = "temperature"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 173 / 210 — `devices/interfaces/touch.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import SensorSample

class TouchSensor:
    capability = "touch"

    def read(self) -> SensorSample:
        raise NotImplementedError

========================================================================================
```

### SCRIPT 174 / 210 — `devices/permissions.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class PermissionManager:
    def __init__(self):
        self.grants: dict[str, bool] = {}

    def set_grant(self, capability: str, granted: bool):
        self.grants[capability] = bool(granted)

    def allowed(self, capability: str) -> bool:
        return self.grants.get(capability, False)

========================================================================================
```

### SCRIPT 175 / 210 — `devices/registry.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class DeviceRegistry:
    def __init__(self):
        self.devices: dict[str, dict] = {}

    def register(self, device_id: str, kind: str, metadata=None):
        self.devices[device_id] = {
            "id": device_id, "kind": kind, "metadata": metadata or {}
        }

    def get(self, device_id):
        return self.devices.get(device_id)

========================================================================================
```

### SCRIPT 176 / 210 — `devices/resource_monitor.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ResourceMonitor:
    def snapshot(self) -> dict:
        return {
            "battery": None,
            "cpu_load": None,
            "memory_used": None,
            "temperature": None,
            "network": None,
        }

========================================================================================
```

### SCRIPT 177 / 210 — `ai/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 178 / 210 — `ai/audio/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 179 / 210 — `ai/audio/provider.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class AudioProvider:
    def transcribe(self, audio):
        return {"text": "", "confidence": 0.0}

========================================================================================
```

### SCRIPT 180 / 210 — `ai/providers/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 181 / 210 — `ai/providers/base.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ModelProvider:
    name = "base"

    def generate(self, prompt, **kwargs):
        raise NotImplementedError

========================================================================================
```

### SCRIPT 182 / 210 — `ai/providers/cpu.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import ModelProvider

class CPUProvider(ModelProvider):
    name = "cpu"

========================================================================================
```

### SCRIPT 183 / 210 — `ai/providers/gpu.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import ModelProvider

class GPUProvider(ModelProvider):
    name = "gpu"

========================================================================================
```

### SCRIPT 184 / 210 — `ai/providers/npu.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from .base import ModelProvider

class NPUProvider(ModelProvider):
    name = "npu"

========================================================================================
```

### SCRIPT 185 / 210 — `ai/providers/registry.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ProviderRegistry:
    def __init__(self):
        self.providers = {}

    def register(self, provider):
        self.providers[provider.name] = provider

    def select(self, preferred=None):
        if preferred and preferred in self.providers:
            return self.providers[preferred]
        return next(iter(self.providers.values()), None)

========================================================================================
```

### SCRIPT 186 / 210 — `ai/speech/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 187 / 210 — `ai/speech/provider.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SpeechProvider:
    def synthesize(self, text):
        return {"audio": None}

========================================================================================
```

### SCRIPT 188 / 210 — `ai/vision/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 189 / 210 — `ai/vision/provider.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VisionProvider:
    def analyze(self, frame):
        return {"detections": [], "confidence": 0.0}

========================================================================================
```

### SCRIPT 190 / 210 — `app/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 191 / 210 — `app/compatibility_bridge.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CompatibilityBridge:
    """Routes old v4.7 objects into new interfaces during migration."""
    def __init__(self, brain, memory, personality):
        self.brain = brain
        self.memory = memory
        self.personality = personality

========================================================================================
```

### SCRIPT 192 / 210 — `app/lifecycle.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class Lifecycle:
    def __init__(self, runtime):
        self.runtime = runtime

    def boot(self):
        self.runtime.start()

    def shutdown(self):
        self.runtime.stop()

========================================================================================
```

### SCRIPT 193 / 210 — `app/runtime.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VeraRuntime:
    def __init__(self, event_bus, executive):
        self.event_bus = event_bus
        self.executive = executive
        self.running = False

    def start(self):
        self.running = True

    def stop(self):
        self.running = False

========================================================================================
```

### SCRIPT 194 / 210 — `simulation/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 195 / 210 — `simulation/benchmarks.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class CognitiveBenchmark:
    def run(self, subject):
        return {"subject": subject.__class__.__name__, "score": None}

========================================================================================
```

### SCRIPT 196 / 210 — `simulation/fault_injection.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class FaultInjector:
    def sensor_failure(self, name):
        return {"fault": "sensor_failure", "sensor": name}

    def network_loss(self):
        return {"fault": "network_loss"}

========================================================================================
```

### SCRIPT 197 / 210 — `simulation/replay.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class ReplayScenario:
    def __init__(self, events):
        self.events = list(events)

    def run(self, bus):
        for event in self.events:
            bus.publish(event)

========================================================================================
```

### SCRIPT 198 / 210 — `simulation/sensor_world.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class SensorWorld:
    def emit(self):
        return []

========================================================================================
```

### SCRIPT 199 / 210 — `simulation/virtual_world.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
class VirtualWorld:
    def __init__(self):
        self.state = {}

    def set(self, key, value):
        self.state[key] = value

========================================================================================
```

### SCRIPT 200 / 210 — `tests/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 201 / 210 — `tests/core/test_core_overlays.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from core.cognitive_state import CognitiveState, ProcessingPhase, CognitiveLoadLevel
from core.cognition.attention import AttentionCandidate, AttentionController
from core.module_registry import ModuleDefinition, ModuleRegistry
from core.validation import validate_unit_interval


def test_cognitive_state_bounded_and_loads():
    state = CognitiveState(percept_capacity=2, attention_capacity=2, goal_capacity=2)
    state.begin_cycle("hello")
    state.set_phase(ProcessingPhase.THINKING)
    state.add_percept(__import__("core.cognitive_state", fromlist=["Percept"]).Percept("text", "text", "hello"))
    state.add_percept(__import__("core.cognitive_state", fromlist=["Percept"]).Percept("text", "text", "again"))
    state.add_percept(__import__("core.cognitive_state", fromlist=["Percept"]).Percept("text", "text", "third"))
    assert len(state.percepts) == 2
    state.update_load(perceptual=0.7, attentional=0.7, reasoning=0.9, working_memory=0.8)
    assert state.cognitive_load.level in (CognitiveLoadLevel.HIGH, CognitiveLoadLevel.SATURATED, CognitiveLoadLevel.THROTTLED)


def test_attention_selection_is_bounded_and_explainable():
    controller = AttentionController(capacity=2)
    chosen = controller.select([
        AttentionCandidate("low", relevance=0.1),
        AttentionCandidate("high", relevance=1.0, urgency=0.8),
        AttentionCandidate("mid", relevance=0.7),
    ])
    assert len(chosen) == 2
    assert controller.primary().key == "high"
    assert "score" in controller.explain(controller.primary())


def test_registry_detects_ownership_conflicts():
    registry = ModuleRegistry()
    registry.register(ModuleDefinition("a", "A", "core", writes_state=["x"]))
    registry.register(ModuleDefinition("b", "B", "core", writes_state=["x"]))
    errors = registry.validate()
    assert any("ownership conflict" in error for error in errors)


def test_validation_unit_interval():
    assert validate_unit_interval(0.0) == 0.0
    assert validate_unit_interval(1.0) == 1.0

========================================================================================
```

### SCRIPT 202 / 210 — `tests/test_scaffold.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
from core.events.bus import EventBus
from core.events.types import Event
from core.cognition.cellular_memory import CognitiveCellField
from core.cognition.working_memory import BoundedWorkingMemory, WorkingItem


def test_event_bus():
    seen = []
    bus = EventBus()
    bus.subscribe("test", seen.append)
    bus.publish(Event("test", "unit"))
    assert len(seen) == 1


def test_cellular_field():
    field = CognitiveCellField(3, 3)
    field.cells[1][1].activation = 1.0
    field.step()
    assert field.cells[1][1].activation < 1.0


def test_working_memory_capacity():
    wm = BoundedWorkingMemory(2)
    wm.note(WorkingItem("a", salience=1))
    wm.note(WorkingItem("b", salience=1))
    wm.note(WorkingItem("c", salience=1))
    assert len(wm.items) == 2

========================================================================================
```

### SCRIPT 203 / 210 — `docs/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 204 / 210 — `core/__init__.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
========================================================================================
```

### SCRIPT 205 / 210 — `core/cognitive_state.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Vera Bishop — centralized bounded cognitive state.

State only: no reasoning, perception, memory retrieval, personality logic,
or hardware control. Higher layers consume and update this state through
explicit interfaces.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import time
import uuid
from typing import Any, Optional


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, float(value)))


class ProcessingPhase(str, Enum):
    IDLE = "idle"
    PERCEIVING = "perceiving"
    ATTENDING = "attending"
    THINKING = "thinking"
    REASONING = "reasoning"
    DECIDING = "deciding"
    ACTING = "acting"
    LEARNING = "learning"
    RECOVERING = "recovering"


class CognitiveLoadLevel(str, Enum):
    NORMAL = "normal"
    ELEVATED = "elevated"
    HIGH = "high"
    SATURATED = "saturated"
    THROTTLED = "throttled"


@dataclass
class Percept:
    source: str
    modality: str
    data: Any
    confidence: float = 1.0
    salience: float = 0.5
    timestamp: float = field(default_factory=time.time)
    percept_id: str = field(default_factory=lambda: uuid.uuid4().hex)

    def __post_init__(self) -> None:
        self.confidence = _clamp(self.confidence)
        self.salience = _clamp(self.salience)


@dataclass
class AttentionTarget:
    label: str
    priority: float = 0.5
    source_id: Optional[str] = None
    timestamp: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        self.priority = _clamp(self.priority)


@dataclass
class CognitiveGoal:
    description: str
    priority: float = 0.5
    progress: float = 0.0
    active: bool = True

    def __post_init__(self) -> None:
        self.priority = _clamp(self.priority)
        self.progress = _clamp(self.progress)


@dataclass
class CognitiveLoad:
    perceptual: float = 0.0
    attentional: float = 0.0
    working_memory: float = 0.0
    reasoning: float = 0.0
    planning: float = 0.0
    level: CognitiveLoadLevel = CognitiveLoadLevel.NORMAL

    def total(self) -> float:
        value = (
            self.perceptual * 0.15
            + self.attentional * 0.20
            + self.working_memory * 0.25
            + self.reasoning * 0.25
            + self.planning * 0.15
        )
        return _clamp(value)

    def update_level(self) -> CognitiveLoadLevel:
        score = self.total()
        if score < 0.25:
            self.level = CognitiveLoadLevel.NORMAL
        elif score < 0.50:
            self.level = CognitiveLoadLevel.ELEVATED
        elif score < 0.75:
            self.level = CognitiveLoadLevel.HIGH
        elif score < 0.90:
            self.level = CognitiveLoadLevel.SATURATED
        else:
            self.level = CognitiveLoadLevel.THROTTLED
        return self.level


@dataclass
class HardwareSnapshot:
    cpu_usage: Optional[float] = None
    memory_usage: Optional[float] = None
    gpu_usage: Optional[float] = None
    temperature_c: Optional[float] = None
    battery_percent: Optional[float] = None
    thermal_warning: bool = False
    resource_warning: bool = False
    timestamp: float = field(default_factory=time.time)

    def normalize(self) -> None:
        for field_name in (
            "cpu_usage", "memory_usage", "gpu_usage", "battery_percent"
        ):
            value = getattr(self, field_name)
            if value is not None:
                setattr(self, field_name, _clamp(value))
        self.timestamp = time.time()


class CognitiveState:
    """Bounded, serializable current-state surface for cognition."""

    def __init__(
        self,
        percept_capacity: int = 16,
        attention_capacity: int = 7,
        goal_capacity: int = 8,
    ) -> None:
        if percept_capacity < 1 or attention_capacity < 1 or goal_capacity < 1:
            raise ValueError("State capacities must be positive.")
        self.percept_capacity = int(percept_capacity)
        self.attention_capacity = int(attention_capacity)
        self.goal_capacity = int(goal_capacity)
        self.created_at = time.time()
        self.updated_at = self.created_at
        self.phase = ProcessingPhase.IDLE
        self.current_input: Optional[str] = None
        self.percepts: list[Percept] = []
        self.attention: list[AttentionTarget] = []
        self.goals: list[CognitiveGoal] = []
        self.cognitive_load = CognitiveLoad()
        self.hardware = HardwareSnapshot()
        self.current_thought_id: Optional[str] = None
        self.current_decision_id: Optional[str] = None
        self.confidence = 0.0
        self.uncertainty = 1.0
        self.cycle_count = 0
        self.metadata: dict[str, Any] = {}

    def touch(self) -> None:
        self.updated_at = time.time()

    def begin_cycle(self, user_input: Optional[str] = None) -> None:
        self.cycle_count += 1
        self.current_input = user_input
        self.phase = ProcessingPhase.PERCEIVING
        self.touch()

    def set_phase(self, phase: ProcessingPhase) -> None:
        self.phase = ProcessingPhase(phase)
        self.touch()

    def add_percept(self, percept: Percept) -> None:
        self.percepts.append(percept)
        self.percepts = self.percepts[-self.percept_capacity:]
        self.touch()

    def focus(self, label: str, priority: float = 0.5, source_id: Optional[str] = None) -> None:
        self.attention = [x for x in self.attention if x.label != label]
        self.attention.append(AttentionTarget(label, priority, source_id))
        self.attention.sort(key=lambda x: x.priority, reverse=True)
        self.attention = self.attention[: self.attention_capacity]
        self.touch()

    def add_goal(self, description: str, priority: float = 0.5) -> CognitiveGoal:
        goal = CognitiveGoal(description, priority)
        self.goals.append(goal)
        self.goals.sort(key=lambda x: x.priority, reverse=True)
        self.goals = self.goals[: self.goal_capacity]
        self.touch()
        return goal

    def set_confidence(self, confidence: float) -> None:
        self.confidence = _clamp(confidence)
        self.uncertainty = 1.0 - self.confidence
        self.touch()

    def update_load(self, **values: float) -> CognitiveLoadLevel:
        for name in ("perceptual", "attentional", "working_memory", "reasoning", "planning"):
            if name in values:
                setattr(self.cognitive_load, name, _clamp(values[name]))
        level = self.cognitive_load.update_level()
        self.touch()
        return level

    def update_hardware(self, **values: Any) -> None:
        for key, value in values.items():
            if not hasattr(self.hardware, key):
                raise AttributeError(f"Unknown hardware state field: {key}")
            setattr(self.hardware, key, value)
        self.hardware.normalize()
        self.touch()

    def snapshot(self) -> dict[str, Any]:
        return {
            "phase": self.phase.value,
            "cycle_count": self.cycle_count,
            "current_input": self.current_input,
            "attention": [x.label for x in self.attention],
            "goals": [x.description for x in self.goals if x.active],
            "current_thought_id": self.current_thought_id,
            "current_decision_id": self.current_decision_id,
            "confidence": self.confidence,
            "uncertainty": self.uncertainty,
            "cognitive_load": {
                "total": self.cognitive_load.total(),
                "level": self.cognitive_load.level.value,
            },
            "hardware": {
                "cpu_usage": self.hardware.cpu_usage,
                "memory_usage": self.hardware.memory_usage,
                "gpu_usage": self.hardware.gpu_usage,
                "temperature_c": self.hardware.temperature_c,
            },
        }


__all__ = [
    "ProcessingPhase",
    "CognitiveLoadLevel",
    "Percept",
    "AttentionTarget",
    "CognitiveGoal",
    "CognitiveLoad",
    "HardwareSnapshot",
    "CognitiveState",
]

========================================================================================
```

### SCRIPT 206 / 210 — `core/errors.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Canonical Vera error taxonomy."""
from __future__ import annotations
from typing import Any, Mapping


class ErrorCode:
    UNKNOWN = "VERA-0000"
    CONFIGURATION = "VERA-1000"
    DEPENDENCY = "VERA-1100"
    RUNTIME = "VERA-2000"
    MEMORY = "VERA-3000"
    COGNITION = "VERA-4000"
    PERCEPTION = "VERA-5000"
    HARDWARE = "VERA-6000"
    NETWORK = "VERA-7000"
    SECURITY = "VERA-8000"
    PLUGIN = "VERA-9000"


class VeraError(Exception):
    code = ErrorCode.UNKNOWN

    def __init__(
        self,
        message: str,
        *,
        context: Mapping[str, Any] | None = None,
        cause: BaseException | None = None,
    ) -> None:
        super().__init__(message)
        self.message = str(message)
        self.context = dict(context or {})
        self.cause = cause

    def to_dict(self) -> dict[str, Any]:
        result = {
            "type": type(self).__name__,
            "code": self.code,
            "message": self.message,
            "context": dict(self.context),
        }
        if self.cause is not None:
            result["cause"] = {
                "type": type(self.cause).__name__,
                "message": str(self.cause),
            }
        return result

    def __str__(self) -> str:
        return f"[{self.code}] {self.message}"


class ConfigurationError(VeraError):
    code = ErrorCode.CONFIGURATION


class DependencyError(VeraError):
    code = ErrorCode.DEPENDENCY


class RuntimeErrorBase(VeraError):
    code = ErrorCode.RUNTIME


class InitializationError(RuntimeErrorBase):
    pass


class ShutdownError(RuntimeErrorBase):
    pass


class StateError(RuntimeErrorBase):
    pass


class MemoryErrorBase(VeraError):
    code = ErrorCode.MEMORY


class MemoryIntegrityError(MemoryErrorBase):
    pass


class MemoryCapacityError(MemoryErrorBase):
    pass


class CognitionError(VeraError):
    code = ErrorCode.COGNITION


class ReasoningError(CognitionError):
    pass


class ProcessingError(CognitionError):
    pass


class PerceptionError(VeraError):
    code = ErrorCode.PERCEPTION


class SensorError(PerceptionError):
    pass


class SensorUnavailableError(SensorError):
    pass


class HardwareError(VeraError):
    code = ErrorCode.HARDWARE


class DeviceUnavailableError(HardwareError):
    pass


class ThermalError(HardwareError):
    pass


class SafetyError(VeraError):
    code = ErrorCode.SECURITY


class PluginError(VeraError):
    code = ErrorCode.PLUGIN

========================================================================================
```

### SCRIPT 207 / 210 — `core/events.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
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

========================================================================================
```

### SCRIPT 208 / 210 — `core/module_registry.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Vera module registry and architecture-integrity checks."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any


class ModuleStatus(str, Enum):
    PLANNED = "planned"
    DESIGNED = "designed"
    IMPLEMENTED = "implemented"
    TESTED = "tested"
    INTEGRATED = "integrated"
    STABLE = "stable"
    EXPERIMENTAL = "experimental"
    DEPRECATED = "deprecated"
    REPLACED = "replaced"
    BLOCKED = "blocked"
    DEFERRED = "deferred"


@dataclass
class ModuleDefinition:
    module_id: str
    name: str
    layer: str
    status: ModuleStatus = ModuleStatus.PLANNED
    version: str = "0.1.0"
    dependencies: list[str] = field(default_factory=list)
    responsibilities: list[str] = field(default_factory=list)
    non_responsibilities: list[str] = field(default_factory=list)
    reads_state: list[str] = field(default_factory=list)
    writes_state: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["status"] = self.status.value
        return data


class ModuleRegistry:
    """Explicit registry; registration never silently overwrites a module."""

    def __init__(self) -> None:
        self._modules: dict[str, ModuleDefinition] = {}

    def register(self, module: ModuleDefinition) -> None:
        if not module.module_id.strip() or not module.name.strip():
            raise ValueError("module_id and name are required")
        if module.module_id in module.dependencies:
            raise ValueError("a module cannot depend on itself")
        if module.module_id in self._modules:
            raise ValueError(f"module already registered: {module.module_id}")
        self._modules[module.module_id] = module

    def get(self, module_id: str) -> ModuleDefinition:
        try:
            return self._modules[module_id]
        except KeyError:
            raise KeyError(f"unknown module: {module_id}") from None

    def all(self) -> tuple[ModuleDefinition, ...]:
        return tuple(self._modules[key] for key in sorted(self._modules))

    def validate(self) -> list[str]:
        errors: list[str] = []
        writers: dict[str, list[str]] = {}
        for module in self._modules.values():
            for dep in module.dependencies:
                if dep not in self._modules:
                    errors.append(f"{module.module_id}: missing dependency {dep}")
            for state in module.writes_state:
                writers.setdefault(state, []).append(module.module_id)
        for state, ids in writers.items():
            if len(set(ids)) > 1:
                errors.append(f"state ownership conflict: {state} <- {sorted(set(ids))}")
        errors.extend(self._cycles())
        return errors

    def _cycles(self) -> list[str]:
        errors: list[str] = []
        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(node: str, path: list[str]) -> None:
            if node in visiting:
                start = path.index(node) if node in path else 0
                errors.append("dependency cycle: " + " -> ".join(path[start:] + [node]))
                return
            if node in visited:
                return
            visiting.add(node)
            for dep in self._modules[node].dependencies:
                if dep in self._modules:
                    visit(dep, path + [node])
            visiting.remove(node)
            visited.add(node)

        for module_id in self._modules:
            visit(module_id, [])
        return errors

========================================================================================
```

### SCRIPT 209 / 210 — `core/types.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Vera Bishop — shared domain contracts.

This module defines WHAT data means. It does not implement cognition,
memory storage, personality, perception, hardware access, or action.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional, Tuple

SCHEMA_VERSION = 1


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Modality(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    SENSOR = "sensor"
    TOUCH = "touch"
    LOCATION = "location"
    ENVIRONMENT = "environment"


class SignalKind(str, Enum):
    INPUT = "input"
    OUTPUT = "output"
    STATE = "state"
    EVENT = "event"


class MemoryKind(str, Enum):
    WORKING = "working"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    PROCEDURAL = "procedural"
    SELF = "self"
    ASSOCIATIVE = "associative"


class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class Timestamp:
    value: datetime = field(default_factory=utc_now)

    def __post_init__(self) -> None:
        if self.value.tzinfo is None or self.value.utcoffset() is None:
            raise ValueError("Timestamp must be timezone-aware.")

    def iso(self) -> str:
        return self.value.astimezone(timezone.utc).isoformat()


@dataclass(frozen=True)
class Confidence:
    value: float
    source: str = "unknown"

    def __post_init__(self) -> None:
        if not 0.0 <= self.value <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0.")


@dataclass(frozen=True)
class SensorReading:
    sensor_id: str
    modality: Modality
    value: Any
    unit: Optional[str] = None
    timestamp: Timestamp = field(default_factory=Timestamp)
    confidence: Confidence = field(default_factory=lambda: Confidence(1.0, "device"))
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class InputSignal:
    signal_id: str
    modality: Modality
    kind: SignalKind
    payload: Any
    timestamp: Timestamp = field(default_factory=Timestamp)
    priority: Priority = Priority.NORMAL
    confidence: Confidence = field(default_factory=lambda: Confidence(1.0, "system"))
    source: str = "unknown"
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class CognitiveBudget:
    max_active_items: int = 7
    max_parallel_tasks: int = 4
    max_context_tokens: int = 4096
    max_sensor_events_per_cycle: int = 32
    max_reasoning_depth: int = 8

    def __post_init__(self) -> None:
        for name, value in self.__dict__.items():
            if value <= 0:
                raise ValueError(f"{name} must be positive.")


@dataclass(frozen=True)
class CognitiveState:
    attention_items: Tuple[str, ...] = ()
    active_tasks: Tuple[str, ...] = ()
    workload: float = 0.0
    budget: CognitiveBudget = field(default_factory=CognitiveBudget)

    def __post_init__(self) -> None:
        if not 0.0 <= self.workload <= 1.0:
            raise ValueError("workload must be between 0.0 and 1.0.")
        if len(self.attention_items) > self.budget.max_active_items:
            raise ValueError("attention_items exceeds active-item budget.")
        if len(self.active_tasks) > self.budget.max_parallel_tasks:
            raise ValueError("active_tasks exceeds parallel-task budget.")


@dataclass(frozen=True)
class MemoryReference:
    memory_id: str
    kind: MemoryKind
    relevance: float = 0.0
    confidence: float = 1.0

    def __post_init__(self) -> None:
        if not 0.0 <= self.relevance <= 1.0:
            raise ValueError("relevance must be between 0.0 and 1.0.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0.")


@dataclass(frozen=True)
class ThoughtCandidate:
    thought_id: str
    content: str
    source_signals: Tuple[str, ...] = ()
    memory_refs: Tuple[MemoryReference, ...] = ()
    priority: Priority = Priority.NORMAL
    confidence: Confidence = field(default_factory=lambda: Confidence(0.5, "inference"))
    created_at: Timestamp = field(default_factory=Timestamp)

    def __post_init__(self) -> None:
        if not self.content.strip():
            raise ValueError("ThoughtCandidate.content cannot be empty.")


@dataclass(frozen=True)
class ActionRequest:
    action_id: str
    name: str
    arguments: Mapping[str, Any] = field(default_factory=dict)
    priority: Priority = Priority.NORMAL
    requires_confirmation: bool = True


@dataclass(frozen=True)
class SafetyDecision:
    allowed: bool
    reason: str
    priority: Priority = Priority.NORMAL


@dataclass(frozen=True)
class EventEnvelope:
    event_id: str
    kind: str
    payload: Any
    timestamp: Timestamp = field(default_factory=Timestamp)
    source: str = "unknown"
    schema_version: int = SCHEMA_VERSION
    correlation_id: Optional[str] = None

========================================================================================
```

### SCRIPT 210 / 210 — `core/validation.py`

**Source state:** AUTHORITATIVE ORDERED SOURCE  
**Provenance:** `VERA_ALL_SCRIPTS_ORDERED.txt`  

```python
"""Small, deterministic validation primitives for Vera core boundaries."""
from __future__ import annotations
from collections.abc import Mapping, Sequence
import math
from typing import Any


def require_type(value: Any, expected_type: Any, name: str = "value") -> Any:
    if not isinstance(value, expected_type):
        raise TypeError(f"{name} must be {_name(expected_type)}; got {type(value).__name__}")
    return value


def _name(expected_type: Any) -> str:
    if isinstance(expected_type, tuple):
        return " or ".join(t.__name__ for t in expected_type)
    return expected_type.__name__


def require_nonempty_string(value: Any, name: str = "value") -> str:
    require_type(value, str, name)
    if not value.strip():
        raise ValueError(f"{name} must not be empty")
    return value


def validate_range(value: float, minimum: float | None = None, maximum: float | None = None, name: str = "value") -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be numeric")
    if not math.isfinite(float(value)):
        raise ValueError(f"{name} must be finite")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} must be <= {maximum}")
    return float(value)


def validate_unit_interval(value: float, name: str = "value") -> float:
    return validate_range(value, 0.0, 1.0, name)


def require_mapping(value: Any, name: str = "value") -> Mapping:
    if not isinstance(value, Mapping):
        raise TypeError(f"{name} must be a mapping")
    return value


def require_sequence(value: Any, name: str = "value") -> Sequence:
    if isinstance(value, (str, bytes, bytearray)) or not isinstance(value, Sequence):
        raise TypeError(f"{name} must be a sequence")
    return value
```

## Conversation Revision Registry

These records are preserved as later conversational work and must not silently overwrite the canonical 001–210 source.

### 070 — `core/cognition/causal.py` — Conversation Revision

A substantially expanded bounded symbolic causal model was developed later in conversation. The revision introduced provenance-aware evidence, competing support/opposition, temporal relations, bounded confidence/strength, causal explanations, prediction-support queries, conflict inspection, serialization/restoration, graph-facing support, and a dependency-light self-test. The governing rule was retained explicitly: **correlation does not automatically become causation**.

### 099 — Cognitive Integration Verification — Conversation Revision

A cognitive integration verification layer was developed to test importability and the established causal contract, including serialization, directionality, bounded values, temporal ordering, and cross-module importability. Where exact recovered public APIs were not established, the tests intentionally avoided inventing contracts.

### 100 — Cognitive Core Milestone — Conversation Revision

A milestone/release gate was developed to verify required cognitive module registration, imports, the 099 integration layer, and passing integration checks before reporting READY.

### 101–106 — Learning Architecture — Conversation Revision

Later conversation work expanded the learning architecture into a learning coordinator, experience buffer, consolidation engine, reinforcement engine, adaptation engine, and association-learning substrate. The Notion recovery ledger identifies these as conversation revisions rather than replacements for the canonical numbered source.

### 110 — `core/subconscious/consolidator.py` — Conversation Revision

The subconscious consolidator was expanded beyond the original bounded scaffold into a candidate-scoring, confidence/reinforcement/recency-aware, bounded, deterministic and explainable consolidation layer with duplicate suppression, adapters, serialization/configuration support, and self-test. Its architectural boundary remains advisory: subconscious processing may propose candidates but must not silently override the executive.

## 211–260 Recovery Register

| Number | Status | Evidence Available |
|---:|---|---|
| 211 | **NEW BUILD 211 — IMPLEMENTED REVISION** | `app/runtime.py`; revision implemented and validated in Build 211; provenance is this build, not historical recovery. |
| 212 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 213 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 214 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 215 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 216 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 217 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 218 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 219 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 220 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 221 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 222 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 223 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 224 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 225 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 226 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 227 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 228 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 229 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 230 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 231 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 232 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 233 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 234 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 235 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 236 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 237 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 238 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 239 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 240 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 241 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 242 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 243 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 244 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 245 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 246 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 247 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 248 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 249 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 250 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 251 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 252 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 253 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 254 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 255 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 256 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 257 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 258 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 259 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |
| 260 | **MISSING / RECOVERY REQUIRED** | No authoritative numbered source artifact was found in the currently accessible conversation/library/Notion archives. |

## Recovery Sources Consulted

1. `VERA_ALL_SCRIPTS_ORDERED.txt` — explicit SCRIPT 001 / 210 through SCRIPT 210 / 210.
2. `Vera_Long_Horizon_Cognitive_Platform_Script_Workbook.pdf` — original 208-file scaffold and implementation workbook.
3. `VeraBishopadvancedwork.zip` — packaged project/source archive corresponding to the advanced working bundle.
4. `Vera_Long_Horizon_Cognitive_Platform_Roadmap.pdf` and `...Roadmap_v2.pdf` — architecture, roadmap, ownership, testing, and future-proofing records.
5. Notion `Vera Bishop — Long-Horizon Cognitive Platform` and `VERA BISHOP — Master Recovery Ledger v1.1` — durable recovery and provenance records.
6. Build 211 working package — lifecycle kernel source, package exports, legacy-event migration seam, tests, and test report.

## Integrity Notes

The 001–210 section is source preservation. It is not a claim that every script is production-complete. The platform's own workbook explicitly describes the code as a scaffold/interface-oriented foundation. Proposed architecture and conversation revisions are intentionally separated from canonical source.

The historical source anchor is complete through 210. Build 211 is now present as a new runtime-kernel revision with its complete code and tests included below. Historical source for 212–260 is still not established; these slots remain explicit so later recovered or newly commissioned work can be added without silently rewriting the original numbering.

## Build 211 — Runtime Lifecycle Kernel (New Implementation Revision)

**Status:** implemented and validated in the working package.  
**Provenance:** new revision created after canonical source 210; not represented as a recovered historic script.  
**Package version:** 0.2.0.  
**Test result:** 20 passed; `compileall` successful.

### Purpose

The source scaffold ended with centralized state, error taxonomy, event infrastructure, a module registry, shared domain contracts, and validation primitives. The application runtime was still only a `running = True/False` toggle. Build 211 supplies lifecycle sequencing without taking ownership of cognition, memory policy, personality, provider selection, permissions, or actuator safety.

### `app/runtime.py` — complete revision source

```python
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
```

### `app/lifecycle.py` — complete revision source

```python
"""Small public lifecycle facade for the Vera runtime."""
from __future__ import annotations

from typing import Any


class Lifecycle:
    """Delegate boot/shutdown requests to the runtime's authoritative state machine."""

    def __init__(self, runtime: Any) -> None:
        if runtime is None or not callable(getattr(runtime, "start", None)) or not callable(getattr(runtime, "stop", None)):
            raise TypeError("runtime must expose callable start() and stop() methods")
        self.runtime = runtime

    def boot(self) -> Any:
        return self.runtime.start()

    def shutdown(self) -> Any:
        return self.runtime.stop()
```

### `core/events/__init__.py` — canonical package exports

```python
"""Canonical event infrastructure exports for Vera Bishop.

The package form is authoritative for new code. The sibling historical
``core/events.py`` file is retained for source-history compatibility, but
normal ``import core.events`` resolves to this package.
"""
from .bus import EventBus
from .replay import EventReplay
from .types import Event

__all__ = ["Event", "EventBus", "EventReplay"]
```

### `core/events_legacy.py` — explicit legacy import path

```python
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
```

### `tests/test_runtime_lifecycle.py` — complete validation tests

```python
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
```

### `tests/test_event_public_api.py` — complete package and compatibility tests

```python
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
```

### Build 211 contract summary

1. Components start in registration order and stop in reverse order.
2. Repeated `start()` while running is idempotent.
3. Startup failure produces `InitializationError` and attempts rollback including cleanup of the failing component.
4. Shutdown attempts all cleanup hooks; failed cleanup targets remain eligible for retry.
5. Invalid lifecycle transitions use typed errors rather than silently overlapping operations.
6. Lifecycle events are best-effort observability and cannot mask runtime state or the underlying failure.
7. `snapshot()` exposes a small diagnostic view without serializing component internals.
8. The runtime accepts canonical `publish(Event)` buses and adapter-style `emit(kind, payload, source=...)` buses.
9. The duplicate historical `core/events.py` path conflicts by basename with the `core/events/` package. The original source remains preserved in the 001–210 canonical archive; the old API is mirrored into `core/events_legacy.py` for explicit migration imports.
10. Full cognitive processing is not yet integrated. Next priority is the end-to-end input/observation → cognition → executive decision → expression path, with safety and permission checks in place.
