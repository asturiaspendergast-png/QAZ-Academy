"""
core/contracts/observation.py
=============================

Canonical Observation contract for the Vera Long-Horizon Cognitive Platform.

This is the single, immutable bridge between the external world
(sensors, user input, simulators, system signals) and every higher
cognitive layer. Raw data must become an Observation before any
interpretation, fusion, world-model update, or reasoning may occur.

Ownership
---------
Owns: Observation schema, modality typing, provenance, confidence model,
      validation rules, serialization contract.

Does NOT own: interpretation, fusion, storage, decision-making,
              personality, hardware APIs, or learning policy.

Design laws enforced
--------------------
- Immutable (frozen dataclass)
- Provenance is mandatory
- Confidence and uncertainty are first-class meta-fields
- Schema version is explicit
- No side effects, no global state, no I/O
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional, Union


# ---------------------------------------------------------------------------
# Modality
# ---------------------------------------------------------------------------

class Modality(str, Enum):
    """Canonical sensory / input modalities.

    Extend this enum when a new modality is introduced.
    Do not use free-form strings.
    """
    LANGUAGE   = "language"      # text, tokens, chat
    VISION     = "vision"        # images, video frames, detections
    AUDIO      = "audio"         # waveforms, features, transcripts
    MOTION     = "motion"        # accelerometer, gyro, IMU
    LOCATION   = "location"      # GPS, indoor positioning
    ENVIRONMENT = "environment"  # temperature, humidity, light, pressure
    PROXIMITY  = "proximity"     # near-field, presence
    TOUCH      = "touch"         # haptic, pressure, contact
    SYSTEM     = "system"        # internal events, health, thermal, battery
    SIMULATION = "simulation"    # synthetic / virtual sources
    UNKNOWN    = "unknown"       # fallback only — should be rare


# ---------------------------------------------------------------------------
# Observation
# ---------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Observation:
    """
    Immutable, provenance-carrying unit of perception.

    An Observation is a *fact claim*, not a belief.
    Higher layers may form hypotheses about it; this layer only records
    what arrived, from where, when, and with what reported confidence.
    """

    # --- Identity ----------------------------------------------------------
    observation_id: str

    # --- Core payload ------------------------------------------------------
    modality: Modality
    payload: Any                     # modality-specific content
    source: str                      # device / adapter / user / simulator id

    # --- Temporal ----------------------------------------------------------
    timestamp: datetime              # UTC, timezone-aware

    # --- Quality / Uncertainty ---------------------------------------------
    confidence: float = 1.0          # [0.0, 1.0] — how much the source claims certainty
    uncertainty: float = 0.0         # [0.0, 1.0] — residual epistemic uncertainty

    # --- Provenance & Audit ------------------------------------------------
    provenance: tuple[str, ...] = () # ordered chain of producers / transformers
    schema_version: str = "0.1.0"

    # --- Optional metadata (kept light) ------------------------------------
    quality_flags: tuple[str, ...] = ()   # e.g. ("stale", "low_light", "noisy")
    metadata: Dict[str, Any] = field(default_factory=dict)

    # -----------------------------------------------------------------------
    # Factory
    # -----------------------------------------------------------------------

    @classmethod
    def create(
        cls,
        *,
        modality: Union[Modality, str],
        payload: Any,
        source: str,
        confidence: float = 1.0,
        uncertainty: float = 0.0,
        timestamp: Optional[datetime] = None,
        provenance: Optional[List[str]] = None,
        quality_flags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        observation_id: Optional[str] = None,
        schema_version: str = "0.1.0",
    ) -> "Observation":
        """
        Preferred constructor. Performs validation and normalization.

        Raises
        ------
        ValueError
            On invalid modality, empty source, out-of-range confidence, etc.
        """
        # --- modality ------------------------------------------------------
        if isinstance(modality, str):
            try:
                modality = Modality(modality.lower())
            except ValueError:
                raise ValueError(
                    f"Unknown modality '{modality}'. "
                    f"Valid values: {[m.value for m in Modality]}"
                ) from None

        if not isinstance(modality, Modality):
            raise ValueError("modality must be a Modality enum member")

        # --- source --------------------------------------------------------
        if not source or not str(source).strip():
            raise ValueError("source is mandatory and must be a non-empty string")
        source = str(source).strip()

        # --- confidence / uncertainty --------------------------------------
        confidence = float(confidence)
        uncertainty = float(uncertainty)
        if not (0.0 <= confidence <= 1.0):
            raise ValueError(f"confidence must be in [0.0, 1.0], got {confidence}")
        if not (0.0 <= uncertainty <= 1.0):
            raise ValueError(f"uncertainty must be in [0.0, 1.0], got {uncertainty}")

        # --- timestamp -----------------------------------------------------
        if timestamp is None:
            timestamp = datetime.now(timezone.utc)
        else:
            if timestamp.tzinfo is None:
                # Naïve datetimes are treated as UTC (explicit policy)
                timestamp = timestamp.replace(tzinfo=timezone.utc)
            else:
                timestamp = timestamp.astimezone(timezone.utc)

        # --- identity ------------------------------------------------------
        if observation_id is None:
            observation_id = str(uuid.uuid4())
        else:
            observation_id = str(observation_id)

        # --- provenance & flags --------------------------------------------
        prov = tuple(provenance) if provenance else ()
        flags = tuple(quality_flags) if quality_flags else ()
        meta = dict(metadata) if metadata else {}

        return cls(
            observation_id=observation_id,
            modality=modality,
            payload=payload,
            source=source,
            timestamp=timestamp,
            confidence=confidence,
            uncertainty=uncertainty,
            provenance=prov,
            schema_version=schema_version,
            quality_flags=flags,
            metadata=meta,
        )

    # -----------------------------------------------------------------------
    # Serialization
    # -----------------------------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to a plain JSON-compatible dictionary."""
        d = asdict(self)
        d["modality"] = self.modality.value
        d["timestamp"] = self.timestamp.isoformat()
        # tuples become lists for JSON friendliness
        d["provenance"] = list(self.provenance)
        d["quality_flags"] = list(self.quality_flags)
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Observation":
        """Reconstruct from a dictionary produced by to_dict()."""
        if not isinstance(data, dict):
            raise ValueError("from_dict expects a dict")

        required = {"observation_id", "modality", "payload", "source", "timestamp"}
        missing = required - data.keys()
        if missing:
            raise ValueError(f"Missing required keys: {sorted(missing)}")

        ts = data["timestamp"]
        if isinstance(ts, str):
            ts = datetime.fromisoformat(ts)
            if ts.tzinfo is None:
                ts = ts.replace(tzinfo=timezone.utc)

        return cls.create(
            observation_id=data["observation_id"],
            modality=data["modality"],
            payload=data["payload"],
            source=data["source"],
            timestamp=ts,
            confidence=data.get("confidence", 1.0),
            uncertainty=data.get("uncertainty", 0.0),
            provenance=data.get("provenance"),
            quality_flags=data.get("quality_flags"),
            metadata=data.get("metadata"),
            schema_version=data.get("schema_version", "0.1.0"),
        )

    # -----------------------------------------------------------------------
    # Convenience helpers
    # -----------------------------------------------------------------------

    def with_provenance(self, step: str) -> "Observation":
        """Return a new Observation with an additional provenance step."""
        if not step or not str(step).strip():
            raise ValueError("provenance step must be a non-empty string")
        new_prov = self.provenance + (str(step).strip(),)
        return Observation.create(
            observation_id=self.observation_id,   # keep same id — same logical observation
            modality=self.modality,
            payload=self.payload,
            source=self.source,
            timestamp=self.timestamp,
            confidence=self.confidence,
            uncertainty=self.uncertainty,
            provenance=list(new_prov),
            quality_flags=list(self.quality_flags),
            metadata=dict(self.metadata),
            schema_version=self.schema_version,
        )

    def age_seconds(self, now: Optional[datetime] = None) -> float:
        """Return age of this observation in seconds."""
        if now is None:
            now = datetime.now(timezone.utc)
        if now.tzinfo is None:
            now = now.replace(tzinfo=timezone.utc)
        return max(0.0, (now - self.timestamp).total_seconds())

    def is_stale(self, max_age_seconds: float, now: Optional[datetime] = None) -> bool:
        """Convenience: true if observation is older than max_age_seconds."""
        return self.age_seconds(now) > max_age_seconds

    def __repr__(self) -> str:
        return (
            f"Observation(id={self.observation_id[:8]}…, "
            f"modality={self.modality.value}, "
            f"source={self.source!r}, "
            f"conf={self.confidence:.2f}, "
            f"ts={self.timestamp.isoformat()})"
        )
