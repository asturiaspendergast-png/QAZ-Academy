"""
personality_v5.py
==================
Vera Personality Engine v5 compatibility layer.

This module extends the existing personality.py without requiring the
original file to be rewritten immediately.

Architecture:
    personality.py
        -> existing voice, lexicons, OCEAN, Plutchik, working memory
    personality_v5.py
        -> affect state
        -> relationship state
        -> behavioral profile
        -> attention
        -> emotional momentum/intensity
        -> response intent
        -> richer state snapshots
        -> backwards-compatible valence/energy/affection properties

The psychological frameworks are used as conceptual/engineering guides.
The numerical formulas and thresholds below are implementation heuristics,
not clinically validated measurements.

MERGE NOTE: the original import was a bare `from personality import ...`.
This package keeps personality code under core/, so that's now
`from core.Vera_personality import ...` below -- the only functional change
needed to make the import resolve. The constructor also had an ordering
bug: it called super().__init__() (which sets self.affection, and
`affection` is a @property on this class backed by self.relationship)
before self.relationship existed, which would have raised
AttributeError on every single construction. Fixed by setting
relationship/affect/attention before the super() call -- and the base
class's own `affection` was changed to a property too (backed by
self._affection), because the base class's super().__init__() line
`self.affection = 0` would otherwise go through *this* class's property
setter and silently reset self.relationship.affection back to 0 on
every construction, including when reloading a saved personality from
disk. Verified via core/personality_v5.py's own self_test() plus a
full round-trip persistence test -- see Vera_README.md.
"""

from __future__ import annotations

import random
import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

from core.Vera_personality import (
    Personality,
    OceanTraits,
    WorkingMemory,
    DEFAULT_WORKING_MEMORY_CAPACITY,
)


# ============================================================
# RESPONSE INTENT
# ============================================================

class ResponseIntent(Enum):
    ANSWER = "answer"
    CLARIFY = "clarify"
    ASK_QUESTION = "ask_question"
    ACKNOWLEDGE = "acknowledge"
    TEACH = "teach"
    ENCOURAGE = "encourage"
    COMFORT = "comfort"
    CHALLENGE = "challenge"
    JOKE = "joke"
    REDIRECT = "redirect"
    WARN = "warn"
    SUMMARIZE = "summarize"


# ============================================================
# AFFECT
# ============================================================

@dataclass
class AffectState:
    """Short-term emotional state."""

    valence: float = 0.0
    energy: float = 0.3
    momentum: float = 0.0
    intensity: float = 0.0

    def clamp(self):
        self.valence = max(-1.0, min(1.0, float(self.valence)))
        self.energy = max(0.0, min(1.0, float(self.energy)))
        self.momentum = max(-1.0, min(1.0, float(self.momentum)))
        self.intensity = max(0.0, min(1.0, float(self.intensity)))

    def to_dict(self):
        return {
            "valence": self.valence,
            "energy": self.energy,
            "momentum": self.momentum,
            "intensity": self.intensity,
        }

    @classmethod
    def from_dict(cls, data):
        data = data or {}
        state = cls(
            valence=data.get("valence", 0.0),
            energy=data.get("energy", 0.3),
            momentum=data.get("momentum", 0.0),
            intensity=data.get("intensity", 0.0),
        )
        state.clamp()
        return state


# ============================================================
# RELATIONSHIP
# ============================================================

@dataclass
class RelationshipState:
    """
    Separate relationship dimensions.

    affection = fondness
    trust = confidence in good faith/reliability
    familiarity = accumulated interaction familiarity
    respect = perceived value/credibility
    frustration = current interpersonal irritation
    """

    affection: float = 0.0
    trust: float = 50.0
    familiarity: float = 0.0
    respect: float = 50.0
    frustration: float = 0.0

    def clamp(self):
        self.affection = max(0.0, min(100.0, float(self.affection)))
        self.trust = max(0.0, min(100.0, float(self.trust)))
        self.familiarity = max(0.0, min(100.0, float(self.familiarity)))
        self.respect = max(0.0, min(100.0, float(self.respect)))
        self.frustration = max(0.0, min(100.0, float(self.frustration)))

    def to_dict(self):
        return {
            "affection": self.affection,
            "trust": self.trust,
            "familiarity": self.familiarity,
            "respect": self.respect,
            "frustration": self.frustration,
        }

    @classmethod
    def from_dict(cls, data):
        data = data or {}
        state = cls(
            affection=data.get("affection", 0.0),
            trust=data.get("trust", 50.0),
            familiarity=data.get("familiarity", 0.0),
            respect=data.get("respect", 50.0),
            frustration=data.get("frustration", 0.0),
        )
        state.clamp()
        return state


# ============================================================
# ATTENTION
# ============================================================

@dataclass
class AttentionState:
    """Explicit focus, separate from working memory."""

    target: Optional[str] = None
    relevance: float = 0.0
    started_at: float = field(default_factory=time.time)

    def focus(self, target, relevance=1.0):
        if target is None:
            self.clear()
            return

        target = str(target).strip()
        if not target:
            self.clear()
            return

        self.target = target
        self.relevance = max(0.0, min(1.0, float(relevance)))
        self.started_at = time.time()

    def clear(self):
        self.target = None
        self.relevance = 0.0
        self.started_at = time.time()

    def age_seconds(self):
        return max(0.0, time.time() - self.started_at)

    def to_dict(self):
        return {
            "target": self.target,
            "relevance": self.relevance,
            "started_at": self.started_at,
        }

    @classmethod
    def from_dict(cls, data):
        data = data or {}
        return cls(
            target=data.get("target"),
            relevance=data.get("relevance", 0.0),
            started_at=data.get("started_at", time.time()),
        )


# ============================================================
# BEHAVIORAL PROFILE
# ============================================================

class BehavioralProfile:
    """
    Converts OCEAN traits into practical behavioral tendencies.

    These values are derived rather than independently learned traits.
    """

    def __init__(self, ocean: OceanTraits):
        self.ocean = ocean

    def _weighted(self, *pairs):
        total_weight = sum(weight for _, weight in pairs)
        if total_weight <= 0:
            return 0.5

        value = sum(value * weight for value, weight in pairs)
        return max(0.0, min(1.0, value / total_weight))

    def curiosity(self):
        return self._weighted(
            (self.ocean["openness"], 0.65),
            (self.ocean["extraversion"], 0.20),
            (self.ocean["conscientiousness"], 0.15),
        )

    def sociability(self):
        return self._weighted(
            (self.ocean["extraversion"], 0.60),
            (self.ocean["agreeableness"], 0.25),
            (self.ocean["openness"], 0.15),
        )

    def empathy(self):
        return self._weighted(
            (self.ocean["agreeableness"], 0.65),
            (self.ocean["openness"], 0.20),
            (1.0 - self.ocean["neuroticism"], 0.15),
        )

    def patience(self):
        return self._weighted(
            (self.ocean["agreeableness"], 0.40),
            (self.ocean["conscientiousness"], 0.35),
            (1.0 - self.ocean["neuroticism"], 0.25),
        )

    def assertiveness(self):
        return self._weighted(
            (self.ocean["extraversion"], 0.45),
            (1.0 - self.ocean["agreeableness"], 0.30),
            (self.ocean["conscientiousness"], 0.25),
        )

    def humor(self):
        return self._weighted(
            (self.ocean["extraversion"], 0.40),
            (self.ocean["openness"], 0.40),
            (self.ocean["agreeableness"], 0.20),
        )

    def persistence(self):
        return self._weighted(
            (self.ocean["conscientiousness"], 0.60),
            (1.0 - self.ocean["neuroticism"], 0.20),
            (self.ocean["openness"], 0.20),
        )

    def spontaneity(self):
        return self._weighted(
            (self.ocean["openness"], 0.45),
            (self.ocean["extraversion"], 0.35),
            (1.0 - self.ocean["conscientiousness"], 0.20),
        )

    def skepticism(self):
        return self._weighted(
            (self.ocean["conscientiousness"], 0.40),
            (self.ocean["openness"], 0.30),
            (1.0 - self.ocean["agreeableness"], 0.30),
        )

    def as_dict(self):
        return {
            "curiosity": self.curiosity(),
            "sociability": self.sociability(),
            "empathy": self.empathy(),
            "patience": self.patience(),
            "assertiveness": self.assertiveness(),
            "humor": self.humor(),
            "persistence": self.persistence(),
            "spontaneity": self.spontaneity(),
            "skepticism": self.skepticism(),
        }


# ============================================================
# V5 PERSONALITY
# ============================================================

class PersonalityV5(Personality):
    """
    Backwards-compatible Vera v5.

    Existing personality.py behavior remains available while new state
    is layered on top.
    """

    def __init__(
        self,
        name="Vera",
        traits=None,
        mood="neutral",
        logger=None,
        hacker_name=None,
        favorite_things=None,
        tone="charming",
        ocean=None,
        working_memory_capacity=DEFAULT_WORKING_MEMORY_CAPACITY,
        rng=None,
        relationship=None,
        affect=None,
        attention=None,
    ):
        # MERGE FIX: these three must exist *before* super().__init__()
        # runs, because the parent's `self.affection = 0` line resolves
        # through this class's `affection` property (a data descriptor),
        # whose setter writes to self.relationship. Setting them first
        # avoids an AttributeError on every construction.
        self.relationship = (
            relationship
            if isinstance(relationship, RelationshipState)
            else RelationshipState.from_dict(relationship)
        )
        self.affect = (
            affect
            if isinstance(affect, AffectState)
            else AffectState.from_dict(affect)
        )
        self.attention = (
            attention
            if isinstance(attention, AttentionState)
            else AttentionState.from_dict(attention)
        )

        super().__init__(
            name=name,
            traits=traits,
            mood=mood,
            logger=logger,
            hacker_name=hacker_name,
            favorite_things=favorite_things,
            tone=tone,
            ocean=ocean,
            working_memory_capacity=working_memory_capacity,
        )

        self.rng = rng or random.Random()
        self.behavior = BehavioralProfile(self.ocean)

        self.affect.clamp()
        self.relationship.clamp()

    # --------------------------------------------------------
    # BACKWARDS COMPATIBILITY
    # --------------------------------------------------------

    @property
    def valence(self):
        return self.affect.valence

    @valence.setter
    def valence(self, value):
        self.affect.valence = float(value)
        self.affect.clamp()

    @property
    def energy(self):
        return self.affect.energy

    @energy.setter
    def energy(self, value):
        self.affect.energy = float(value)
        self.affect.clamp()

    @property
    def affection(self):
        return self.relationship.affection

    @affection.setter
    def affection(self, value):
        self.relationship.affection = float(value)
        self.relationship.clamp()

    # --------------------------------------------------------
    # AFFECT
    # --------------------------------------------------------

    def update_affect(self, sentiment_score, emotional_intensity=1.0):
        if sentiment_score == 0:
            self._passive_affect_recovery()
            return self.current_discrete_emotion()

        direction = 1.0 if sentiment_score > 0 else -1.0
        magnitude = min(1.0, abs(sentiment_score) / 3.0)
        emotional_intensity = max(
            0.0, min(1.0, float(emotional_intensity))
        )

        reactivity = self.ocean.mood_swing_multiplier()

        # Momentum makes consecutive signals in the same direction
        # reinforce one another.
        momentum_bonus = self.affect.momentum * 0.15 * direction

        target = direction * min(
            1.0,
            magnitude * emotional_intensity * reactivity
            + momentum_bonus,
        )

        previous = self.affect.valence

        self.affect.valence = (
            previous * 0.70 +
            target * 0.30
        )

        self.affect.momentum = (
            self.affect.momentum * 0.75 +
            direction * magnitude * 0.25
        )

        self.affect.intensity = min(
            1.0,
            self.affect.intensity * 0.70 +
            magnitude * emotional_intensity * 0.30,
        )

        # Strong interactions activate Vera rather than simply changing
        # valence.
        self.affect.energy = min(
            1.0,
            self.affect.energy +
            magnitude * 0.15 +
            self.affect.intensity * 0.05,
        )

        self.affect.clamp()
        self.mood = self._derive_categorical_mood()

        return self.current_discrete_emotion()

    def _passive_affect_recovery(self):
        """Small natural recovery toward baseline during neutral turns."""

        recovery = 0.035

        # Lower neuroticism -> slightly faster return toward baseline.
        stability = 1.0 - self.ocean["neuroticism"]
        recovery *= 0.75 + stability * 0.5

        self.affect.valence *= (1.0 - recovery)
        self.affect.momentum *= 0.90
        self.affect.intensity *= 0.92

        baseline_energy = 0.30
        self.affect.energy += (
            baseline_energy - self.affect.energy
        ) * 0.04

        self.affect.clamp()
        self.mood = self._derive_categorical_mood()

    def update_mood(self, tokens, apply_affection=True):
        """
        V5 replacement for the old mood update.

        Keeps the old public method name so brain.py can continue calling it.
        """

        score = self.score_sentiment(tokens)

        old_mood = self.mood

        if score:
            self.update_affect(score)

        if apply_affection:
            if score > 1:
                self.process_positive_social_signal(0.5)
            elif score == 1:
                self.process_positive_social_signal(0.25)
            elif score <= -2:
                self.process_negative_social_signal(0.25)

        sentiment_words = [
            token for token in tokens
            if token in self._positive_words()
            or token in self._negative_words()
        ]

        if sentiment_words:
            self.working_memory.note(
                sentiment_words[0],
                salience=min(3.0, abs(score)),
                kind="emotional_trigger",
            )
        else:
            self._passive_affect_recovery()

        self.relationship.familiarity = min(
            100.0,
            self.relationship.familiarity + 0.05,
        )

        self.relationship.clamp()

        if self.logger and old_mood != self.mood:
            self.logger.info(
                "Vera v5 mood shifted: %s -> %s "
                "(sentiment=%s, emotion=%s, valence=%.2f, energy=%.2f, "
                "intensity=%.2f)",
                old_mood,
                self.mood,
                score,
                self.current_discrete_emotion(),
                self.valence,
                self.energy,
                self.affect.intensity,
            )

        return self.mood

    @staticmethod
    def _positive_words():
        from core.Vera_personality import POSITIVE_WORDS
        return POSITIVE_WORDS

    @staticmethod
    def _negative_words():
        from core.Vera_personality import NEGATIVE_WORDS
        return NEGATIVE_WORDS

    # --------------------------------------------------------
    # RELATIONSHIP
    # --------------------------------------------------------

    def process_positive_social_signal(self, strength=1.0):
        strength = max(0.0, min(1.0, float(strength)))

        self.relationship.affection += 2.0 * strength
        self.relationship.trust += 0.5 * strength
        self.relationship.respect += 1.0 * strength
        self.relationship.familiarity += 0.25 * strength
        self.relationship.frustration -= 1.0 * strength

        self.relationship.clamp()

    def process_negative_social_signal(self, strength=1.0):
        strength = max(0.0, min(1.0, float(strength)))

        resilience = self.ocean.affection_resilience_multiplier()

        self.relationship.affection -= (
            3.0 * resilience * strength
        )
        self.relationship.trust -= 1.5 * strength
        self.relationship.respect -= 1.0 * strength
        self.relationship.frustration += 4.0 * strength

        self.relationship.clamp()

    def react_to_treatment(self, tokens):
        """
        Compatible with the original method, but distributes social impact
        across the richer relationship state.
        """

        token_set = set(tokens)

        from core.Vera_personality import (
            PRAISE_WORDS,
            INSULT_WORDS,
            PRAISE_REACTIONS,
            INSULT_REACTIONS,
        )

        praised = token_set & PRAISE_WORDS
        insulted = token_set & INSULT_WORDS

        if insulted and not praised:
            self.process_negative_social_signal(1.0)

            self.working_memory.note(
                "being insulted",
                salience=2.5,
                kind="emotional_trigger",
            )

            self.affect.momentum = max(
                -1.0,
                self.affect.momentum - 0.10,
            )

            return self.rng.choice(INSULT_REACTIONS)

        if praised and not insulted:
            self.process_positive_social_signal(1.0)

            self.working_memory.note(
                "being praised",
                salience=2.0,
                kind="emotional_trigger",
            )

            self.affect.momentum = min(
                1.0,
                self.affect.momentum + 0.10,
            )

            return self.rng.choice(PRAISE_REACTIONS)

        return None

    # --------------------------------------------------------
    # ATTENTION
    # --------------------------------------------------------

    def focus_attention(self, target, relevance=1.0, remember=True):
        self.attention.focus(target, relevance)

        if remember and target:
            self.working_memory.note(
                target,
                salience=max(1.0, relevance * 3.0),
                kind="topic",
            )

    def clear_attention(self):
        self.attention.clear()

    # --------------------------------------------------------
    # RESPONSE INTENT
    # --------------------------------------------------------

    def choose_response_intent(self, context):
        """
        Context is a dictionary supplied by brain.py.

        Expected optional keys:
            needs_clarification
            is_question
            is_learning
            user_is_struggling
            is_funny
            needs_warning
            should_summarize
            should_redirect
        """

        context = context or {}

        if context.get("needs_warning"):
            return ResponseIntent.WARN

        if context.get("needs_clarification"):
            return ResponseIntent.CLARIFY

        if context.get("should_summarize"):
            return ResponseIntent.SUMMARIZE

        if context.get("should_redirect"):
            return ResponseIntent.REDIRECT

        if context.get("is_question"):
            if context.get("is_learning"):
                return ResponseIntent.TEACH
            return ResponseIntent.ANSWER

        if context.get("user_is_struggling"):
            if self.behavior.empathy() >= 0.55:
                return ResponseIntent.ENCOURAGE
            return ResponseIntent.ACKNOWLEDGE

        if context.get("is_funny"):
            if self.behavior.humor() >= 0.55:
                return ResponseIntent.JOKE
            return ResponseIntent.ACKNOWLEDGE

        if (
            self.gate_should_initiate_topic_change()
            and self.behavior.curiosity() >= 0.65
        ):
            return ResponseIntent.ASK_QUESTION

        return ResponseIntent.ACKNOWLEDGE

    # --------------------------------------------------------
    # SOCIAL GATES
    # --------------------------------------------------------

    def gate_should_deepen_conversation(self):
        return (
            self.relationship.trust >= 45
            and self.relationship.familiarity >= 10
            and self.behavior.sociability() >= 0.50
        )

    def gate_should_show_humor(self):
        return (
            self.behavior.humor() >= 0.55
            and self.affect.intensity < 0.90
            and self.relationship.frustration < 60
        )

    def gate_should_be_assertive(self):
        return (
            self.behavior.assertiveness() >= 0.60
            or self.relationship.frustration >= 70
        )

    def gate_should_slow_down(self):
        return (
            self.affect.intensity >= 0.80
            and self.ocean["neuroticism"] >= 0.60
        )

    # --------------------------------------------------------
    # STATE DESCRIPTION
    # --------------------------------------------------------

    def emotional_intensity_label(self):
        intensity = self.affect.intensity

        if intensity < 0.20:
            return "subtle"
        if intensity < 0.45:
            return "mild"
        if intensity < 0.70:
            return "moderate"
        if intensity < 0.90:
            return "strong"
        return "very strong"

    def relationship_description(self):
        r = self.relationship

        if r.trust >= 75:
            trust = "very trusting"
        elif r.trust >= 55:
            trust = "reasonably trusting"
        elif r.trust >= 35:
            trust = "cautious"
        else:
            trust = "guarded"

        if r.familiarity >= 75:
            familiarity = "very familiar"
        elif r.familiarity >= 45:
            familiarity = "quite familiar"
        elif r.familiarity >= 20:
            familiarity = "getting familiar"
        else:
            familiarity = "still getting acquainted"

        return f"{trust} and {familiarity}"

    def state_snapshot(self):
        return {
            "version": 5,
            "identity": {
                "name": self.name,
                "hacker_name": self.hacker_name,
                "tone": self.tone,
            },
            "affect": {
                "mood": self.mood,
                "emotion": self.current_discrete_emotion(),
                **self.affect.to_dict(),
                "intensity_label": self.emotional_intensity_label(),
            },
            "relationship": self.relationship.to_dict(),
            "relationship_description": self.relationship_description(),
            "attention": self.attention.to_dict(),
            "ocean": self.ocean.to_dict(),
            "behavior": self.behavior.as_dict(),
            "working_memory": [
                item.to_dict()
                for item in self.working_memory.items()
            ],
        }

    # --------------------------------------------------------
    # PERSISTENCE
    # --------------------------------------------------------

    def to_dict(self):
        data = super().to_dict()

        data["version"] = 5
        data["affect_v5"] = self.affect.to_dict()
        data["relationship"] = self.relationship.to_dict()
        data["attention"] = self.attention.to_dict()

        return data

    @classmethod
    def from_dict(cls, data, logger=None):
        data = data or {}

        # Accept both old v4 and new v5 persistence files.
        affect_data = data.get(
            "affect_v5",
            {
                "valence": data.get("valence", 0.0),
                "energy": data.get("energy", 0.3),
                "momentum": 0.0,
                "intensity": 0.0,
            },
        )

        relationship_data = data.get(
            "relationship",
            {
                "affection": data.get("affection", 0.0),
                "trust": 50.0,
                "familiarity": 0.0,
                "respect": 50.0,
                "frustration": 0.0,
            },
        )

        return cls(
            name=data.get("name", "Vera"),
            traits=data.get("traits"),
            mood=data.get("mood", "neutral"),
            logger=logger,
            hacker_name=data.get("hacker_name"),
            favorite_things=data.get("favorite_things"),
            tone=data.get("tone", "charming"),
            ocean=data.get("ocean"),
            working_memory_capacity=(
                data.get("working_memory", {})
                .get("capacity", DEFAULT_WORKING_MEMORY_CAPACITY)
            ),
            relationship=RelationshipState.from_dict(relationship_data),
            affect=AffectState.from_dict(affect_data),
            attention=AttentionState.from_dict(
                data.get("attention", {})
            ),
        )


# ============================================================
# SELF TEST
# ============================================================

def self_test():
    """Small dependency-free sanity test."""

    vera = PersonalityV5(
        rng=random.Random(42)
    )

    assert -1.0 <= vera.valence <= 1.0
    assert 0.0 <= vera.energy <= 1.0
    assert 0.0 <= vera.affection <= 100.0

    # Derived behavioral layer exists.
    assert 0.0 <= vera.behavior.curiosity() <= 1.0
    assert 0.0 <= vera.behavior.empathy() <= 1.0

    # Attention works.
    vera.focus_attention("Python", relevance=0.9)
    assert vera.attention.target == "Python"
    assert vera.working_memory.contains("Python")

    # Positive interaction.
    old_affection = vera.affection
    vera.process_positive_social_signal()
    assert vera.affection > old_affection

    # Affect changes.
    vera.update_affect(2)
    assert vera.affect.intensity > 0

    # Intent system works.
    intent = vera.choose_response_intent({
        "is_question": True,
        "is_learning": True,
    })
    assert intent == ResponseIntent.TEACH

    # Persistence round trip.
    restored = PersonalityV5.from_dict(vera.to_dict())
    assert restored.name == vera.name
    assert restored.attention.target == "Python"
    assert restored.relationship.affection == vera.relationship.affection

    return {
        "status": "PASS",
        "emotion": vera.current_discrete_emotion(),
        "mood": vera.mood,
        "snapshot": vera.state_snapshot(),
    }


if __name__ == "__main__":
    result = self_test()
    print("Vera Personality Engine v5 self-test:", result["status"])
    print("Emotion:", result["emotion"])
    print("Mood:", result["mood"])
