class LocationInterpreter:
    def interpret(self, sample):
        return {"coordinates": sample.value, "accuracy": None}
