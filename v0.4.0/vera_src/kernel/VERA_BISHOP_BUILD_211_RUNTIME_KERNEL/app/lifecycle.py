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
