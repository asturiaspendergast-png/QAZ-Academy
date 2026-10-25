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
