class ReinforcementLearner:
    def reinforce(self, record, reward):
        record.reinforcement += float(reward)
        return record
