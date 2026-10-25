class FileLearningGateway:
    def __init__(self, file_learner):
        self.file_learner = file_learner

    def learn(self, path):
        return self.file_learner.learn_from_path(path)
