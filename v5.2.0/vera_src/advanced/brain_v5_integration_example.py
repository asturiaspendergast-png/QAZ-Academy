"""
brain_v5_integration_example.py

Minimal migration example.

Keep your existing brain.py intact initially and replace:
    from personality import Personality

with:
    from personality_v5 import PersonalityV5 as Personality

This lets existing calls such as:
    vera.affection
    vera.valence
    vera.energy
    vera.update_mood(...)
    vera.react_to_treatment(...)

continue working while exposing the new v5 API.
"""

from personality_v5 import PersonalityV5 as Personality


def classify_message_context(text):
    lower = text.lower()

    return {
        "is_question": "?" in text,
        "is_learning": any(
            phrase in lower
            for phrase in (
                "how do",
                "how can",
                "teach me",
                "explain",
                "what is",
                "why does",
            )
        ),
        "is_funny": any(
            marker in lower
            for marker in ("lol", "lmao", "haha", "😂", "🤣")
        ),
        "needs_clarification": False,
        "user_is_struggling": any(
            phrase in lower
            for phrase in ("i'm stuck", "im stuck", "i don't understand")
        ),
        "needs_warning": False,
        "should_summarize": False,
        "should_redirect": False,
    }


def example():
    vera = Personality()

    message = "Can you explain how Python classes work?"

    context = classify_message_context(message)

    intent = vera.choose_response_intent(context)

    vera.focus_attention(
        "Python classes",
        relevance=0.95,
    )

    print("Intent:", intent.value)
    print("Attention:", vera.attention.target)
    print("Curiosity:", round(vera.behavior.curiosity(), 3))
    print("State:", vera.state_snapshot())


if __name__ == "__main__":
    example()
