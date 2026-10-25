class MarkovLearningAdapter:
    """Preserves the existing v4.7 Markov/trigram learner while isolating it."""
    def __init__(self, memory):
        self.memory = memory

    def next_word(self, word):
        return self.memory.next_word_candidates(word)

    def next_word_v2(self, pair):
        return self.memory.next_word_candidates_v2(pair)
