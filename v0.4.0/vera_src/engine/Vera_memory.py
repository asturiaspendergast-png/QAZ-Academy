"""
memory.py
---------
Handles everything Vera "remembers" between sessions. All of it is stored
as plain JSON on disk under data/learned and data/memory, so it's easy to
inspect, back up, or hand-edit. Nothing here depends on any ML/AI library --
it is just her own original, growing dataset.
"""

import json
import os
import time
from collections import defaultdict, Counter

from core import Vera_tokenizer as tokenizer


class VeraMemory:
    def __init__(self, learned_dir, memory_dir, logger=None):
        self.learned_dir = learned_dir
        self.memory_dir = memory_dir
        self.logger = logger

        self.vocab_path = os.path.join(learned_dir, "vocabulary.json")
        self.markov_path = os.path.join(learned_dir, "markov_chain.json")
        self.qa_path = os.path.join(learned_dir, "qa_pairs.json")
        self.facts_path = os.path.join(memory_dir, "facts.json")
        self.history_path = os.path.join(memory_dir, "conversation_log.jsonl")

        self.vocabulary = Counter()
        self.markov = defaultdict(Counter)  # word -> next-word counts
        self.qa_pairs = []  # list of {"input":..., "response":..., "weight":...}
        self.facts = {}  # simple key/value facts about the user

        self._load_all()

    # ------------------------------------------------------------------ IO
    def _load_json(self, path, default):
        if not os.path.exists(path):
            return default
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to load {path}: {e}")
            return default

    def _save_json(self, path, data):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            os.replace(tmp, path)
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to save {path}: {e}")

    def _load_all(self):
        vocab_data = self._load_json(self.vocab_path, {})
        self.vocabulary = Counter(vocab_data)

        markov_data = self._load_json(self.markov_path, {})
        self.markov = defaultdict(Counter)
        for word, nxt_counts in markov_data.items():
            self.markov[word] = Counter(nxt_counts)

        self.qa_pairs = self._load_json(self.qa_path, [])
        self.facts = self._load_json(self.facts_path, {})

        if self.logger:
            self.logger.info(
                f"Loaded memory: {len(self.vocabulary)} words, "
                f"{len(self.qa_pairs)} learned exchanges, {len(self.facts)} facts."
            )

    def save_all(self):
        self._save_json(self.vocab_path, dict(self.vocabulary))
        self._save_json(self.markov_path, {w: dict(c) for w, c in self.markov.items()})
        self._save_json(self.qa_path, self.qa_pairs)
        self._save_json(self.facts_path, self.facts)
        if self.logger:
            self.logger.info("Vera's memory has been saved to disk.")

    # -------------------------------------------------------------- learning
    def learn_text(self, text, source="conversation"):
        """Absorb a piece of text: update vocabulary + markov chain."""
        sentences = tokenizer.split_sentences(text)
        if not sentences:
            sentences = [text]
        new_words = 0
        for sentence in sentences:
            tokens = tokenizer.tokenize(sentence)
            for t in tokens:
                if t.isalpha():
                    if t not in self.vocabulary:
                        new_words += 1
                    self.vocabulary[t] += 1
            for a, b in zip(tokens, tokens[1:]):
                self.markov[a][b] += 1
        if self.logger:
            self.logger.info(
                f"Learned from {source}: {len(sentences)} sentence(s), "
                f"{new_words} new word(s). Vocabulary size = {len(self.vocabulary)}."
            )
        return new_words

    def remember_exchange(self, user_input, response, weight=1):
        self.qa_pairs.append({
            "input": user_input,
            "response": response,
            "weight": weight,
            "ts": time.time(),
        })

    def reinforce_last(self, delta):
        if self.qa_pairs:
            self.qa_pairs[-1]["weight"] = max(0, self.qa_pairs[-1].get("weight", 1) + delta)
            if self.logger:
                self.logger.info(f"Reinforced last exchange by {delta:+d}.")

    def set_fact(self, key, value):
        self.facts[key] = value
        if self.logger:
            self.logger.info(f"Learned a new fact: {key} = {value}")

    def log_conversation_line(self, role, text):
        try:
            os.makedirs(os.path.dirname(self.history_path), exist_ok=True)
            with open(self.history_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"role": role, "text": text, "ts": time.time()}) + "\n")
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to write conversation history: {e}")

    def stats(self):
        return {"vocabulary": len(self.vocabulary), "qa_pairs": len(self.qa_pairs),
                "facts": len(self.facts), "markov_words": len(self.markov)}

    def next_word_candidates(self, word):
        return self.markov.get(word)
