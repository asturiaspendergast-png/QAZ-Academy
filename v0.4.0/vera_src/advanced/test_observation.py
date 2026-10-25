"""Unit tests for core.contracts.observation — foundation contract."""

from __future__ import annotations

import pytest
from datetime import datetime, timezone, timedelta
from core.contracts.observation import Observation, Modality


def test_create_minimal_language():
    obs = Observation.create(
        modality=Modality.LANGUAGE,
        payload={"text": "Dia dhuit"},
        source="user_keyboard",
    )
    assert obs.modality is Modality.LANGUAGE
    assert obs.payload == {"text": "Dia dhuit"}
    assert obs.source == "user_keyboard"
    assert 0.0 <= obs.confidence <= 1.0
    assert obs.uncertainty == 0.0
    assert obs.schema_version == "0.1.0"
    assert isinstance(obs.observation_id, str)
    assert len(obs.observation_id) == 36  # uuid4


def test_create_with_string_modality():
    obs = Observation.create(
        modality="vision",
        payload={"detections": []},
        source="camera_front",
        confidence=0.87,
    )
    assert obs.modality is Modality.VISION
    assert obs.confidence == 0.87


def test_invalid_modality_raises():
    with pytest.raises(ValueError, match="Unknown modality"):
        Observation.create(
            modality="smell",
            payload={},
            source="nose",
        )


def test_empty_source_raises():
    with pytest.raises(ValueError, match="source is mandatory"):
        Observation.create(
            modality=Modality.SYSTEM,
            payload={"event": "boot"},
            source="   ",
        )


def test_confidence_clamping_rejects_out_of_range():
    with pytest.raises(ValueError, match="confidence must be in"):
        Observation.create(
            modality=Modality.AUDIO,
            payload={},
            source="mic",
            confidence=1.5,
        )
    with pytest.raises(ValueError, match="uncertainty must be in"):
        Observation.create(
            modality=Modality.AUDIO,
            payload={},
            source="mic",
            uncertainty=-0.1,
        )


def test_immutability():
    obs = Observation.create(
        modality=Modality.LOCATION,
        payload={"lat": 53.3, "lon": -6.2},
        source="gps",
    )
    with pytest.raises(Exception):  # FrozenInstanceError
        obs.confidence = 0.5  # type: ignore


def test_roundtrip_serialization():
    original = Observation.create(
        modality=Modality.MOTION,
        payload={"ax": 0.1, "ay": 0.0, "az": 9.8},
        source="imu0",
        confidence=0.95,
        uncertainty=0.05,
        provenance=["sensor_driver", "calibrator"],
        quality_flags=["calibrated"],
        metadata={"sample_rate_hz": 100},
    )
    d = original.to_dict()
    restored = Observation.from_dict(d)

    assert restored.observation_id == original.observation_id
    assert restored.modality is original.modality
    assert restored.payload == original.payload
    assert restored.source == original.source
    assert restored.confidence == original.confidence
    assert restored.uncertainty == original.uncertainty
    assert restored.provenance == original.provenance
    assert restored.quality_flags == original.quality_flags
    assert restored.metadata == original.metadata
    assert restored.schema_version == original.schema_version
    # timestamp comparison within 1 µs tolerance after isoformat roundtrip
    assert abs((restored.timestamp - original.timestamp).total_seconds()) < 1e-5


def test_with_provenance_preserves_id():
    obs = Observation.create(
        modality=Modality.SYSTEM,
        payload={"msg": "thermal_warning"},
        source="thermal_controller",
    )
    extended = obs.with_provenance("resource_governor")
    assert extended.observation_id == obs.observation_id
    assert extended.provenance == ("resource_governor",)
    assert extended.payload == obs.payload


def test_age_and_stale():
    past = datetime.now(timezone.utc) - timedelta(seconds=30)
    obs = Observation.create(
        modality=Modality.ENVIRONMENT,
        payload={"temp_c": 23.1},
        source="thermo",
        timestamp=past,
    )
    assert 29.0 < obs.age_seconds() < 32.0
    assert obs.is_stale(10.0) is True
    assert obs.is_stale(60.0) is False


def test_naive_datetime_treated_as_utc():
    naive = datetime(2026, 8, 13, 12, 0, 0)  # no tzinfo
    obs = Observation.create(
        modality=Modality.SYSTEM,
        payload={},
        source="test",
        timestamp=naive,
    )
    assert obs.timestamp.tzinfo is not None
    assert obs.timestamp.utcoffset().total_seconds() == 0
