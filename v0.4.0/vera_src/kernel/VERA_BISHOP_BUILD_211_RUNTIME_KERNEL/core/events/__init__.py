"""Canonical event infrastructure exports for Vera Bishop.

The package form is authoritative for new code. The sibling historical
``core/events.py`` file is retained for source-history compatibility, but
normal ``import core.events`` resolves to this package.
"""
from .bus import EventBus
from .replay import EventReplay
from .types import Event

__all__ = ["Event", "EventBus", "EventReplay"]
