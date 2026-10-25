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
