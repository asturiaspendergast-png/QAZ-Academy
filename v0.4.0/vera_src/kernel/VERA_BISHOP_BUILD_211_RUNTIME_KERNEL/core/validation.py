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
