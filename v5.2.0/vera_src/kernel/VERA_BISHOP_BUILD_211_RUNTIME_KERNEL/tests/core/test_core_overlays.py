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
