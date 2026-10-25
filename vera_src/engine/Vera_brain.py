"""
brain.py
--------
Vera's decision-making core. This is the original "engine" of the project:
no PyTorch, no pretrained language model -- just a from-scratch pipeline of

    tokenize -> update mood -> try a plugin -> look for a learned match ->
    otherwise generate a reply from her own Markov chain -> learn from what
    just happened -> remember it for next time.

She starts out simple (a handful of fallback lines) and gets better the
more she's talked to and the more files/datasets she's fed.

Unchanged by the v5 merge: this file calls self.personality.update_mood()
and .flavor() exactly as before. PersonalityV5 is backwards-compatible
with both, so Vera gained the full v5 affect/relationship/attention
system (see Vera_personality_v5.py) without brain.py needing to change
at all -- confirmed by re-running the full smoke test suite against the
merged system.
"""

import random
import re

from core import Vera_tokenizer as tokenizer
import plugins

FALLBACK_LINES = [
    "I'm still learning -- tell me more so I can understand better.",
    "I don't have a great answer for that yet, but I'm listening.",
    "Interesting. Keep talking, I'm picking up on your patterns.",
    "I haven't learned enough about that yet. What do you mean?",
    "Hmm, I'm not sure, but I like learning from you.",
]

GREETING_WORDS = {"hi", "hello", "hey", "yo", "sup"}

# very small, original pattern set for pulling simple facts out of chat
FACT_PATTERNS = [
    (re.compile(r"\bmy name is ([a-zA-Z]+)"), "user_name"),
    (re.compile(r"\bi am ([a-zA-Z]+) years old"), "user_age"),
    (re.compile(r"\bi live in ([a-zA-Z ]+)"), "user_location"),
    (re.compile(r"\bi like ([a-zA-Z ]+)"), "user_likes"),
]

MATCH_THRESHOLD = 0.34
AUTOSAVE_EVERY = 5


class VeraBrain:
    def __init__(self, memory, personality, logger=None):
        self.memory = memory
        self.personality = personality
        self.logger = logger
        self._exchange_count = 0

    # ------------------------------------------------------------- helpers
    def _extract_facts(self, raw_text):
        lowered = raw_text.lower()
        for pattern, key in FACT_PATTERNS:
            m = pattern.search(lowered)
            if m:
                self.memory.set_fact(key, m.group(1).strip())

    def _try_plugins(self, raw_text):
        return plugins.try_plugins(raw_text, context={
            "memory": self.memory,
            "personality": self.personality,
        })

    def _best_learned_match(self, tokens):
        best = None
        best_score = 0.0
        for pair in self.memory.qa_pairs:
            candidate_tokens = tokenizer.tokenize(pair["input"])
            score = tokenizer.word_overlap_score(tokens, candidate_tokens)
            score *= 1 + 0.1 * pair.get("weight", 1)  # reinforced answers rank higher
            if score > best_score:
                best_score = score
                best = pair
        if best and best_score >= MATCH_THRESHOLD:
            return best["response"]
        return None

    def _generate_markov_reply(self, tokens, max_words=14):
        content = tokenizer.content_words(tokens)
        seed = None
        random.shuffle(content)
        for word in content:
            if self.memory.next_word_candidates(word):
                seed = word
                break
        if seed is None:
            if not self.memory.vocabulary:
                return None
            seed = random.choice(list(self.memory.vocabulary.keys()))
            if not self.memory.next_word_candidates(seed):
                return None

        words = [seed]
        current = seed
        for _ in range(max_words - 1):
            candidates = self.memory.next_word_candidates(current)
            if not candidates:
                break
            total = sum(candidates.values())
            r = random.uniform(0, total)
            upto = 0
            chosen = current
            for word, count in candidates.items():
                upto += count
                if upto >= r:
                    chosen = word
                    break
            words.append(chosen)
            current = chosen
        if len(words) < 2:
            return None
        sentence = " ".join(words)
        return sentence[0].upper() + sentence[1:] + "."

    def _greeting_reply(self):
        name = self.memory.facts.get("user_name")
        if name:
            return f"Hey {name.capitalize()}! Good to hear from you."
        return random.choice(["Hey you.", "Hi there!", "Hello again."])

    # -------------------------------------------------------------- main API
    def respond(self, user_input: str) -> str:
        user_input = user_input.strip()
        if not user_input:
            return "..."

        tokens = tokenizer.tokenize(user_input)
        mood = self.personality.update_mood(tokens)
        self._extract_facts(user_input)

        if set(tokens) & GREETING_WORDS and len(tokens) <= 3:
            response = self._greeting_reply()
        else:
            response = self._try_plugins(user_input)
            if response is None:
                response = self._best_learned_match(tokens)
            if response is None:
                response = self._generate_markov_reply(tokens)
            if response is None:
                response = random.choice(FALLBACK_LINES)

        flavor = self.personality.flavor()
        if flavor:
            response = f"{response} {flavor}"

        # she learns from every exchange, including her own reply
        self.memory.learn_text(user_input, source="user")
        self.memory.learn_text(response, source="vera_reply")
        self.memory.remember_exchange(user_input, response)
        self.memory.log_conversation_line("user", user_input)
        self.memory.log_conversation_line("vera", response)

        if self.logger:
            self.logger.info(f"[mood={mood}] user: {user_input!r} -> vera: {response!r}")

        self._exchange_count += 1
        if self._exchange_count % AUTOSAVE_EVERY == 0:
            self.memory.save_all()

        return response

    def feedback(self, good: bool):
        self.memory.reinforce_last(1 if good else -1)

    def learn_from_dataset_text(self, text, source):
        self.memory.learn_text(text, source=source)
        self.memory.save_all()
