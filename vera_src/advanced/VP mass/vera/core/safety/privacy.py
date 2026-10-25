class PrivacyPolicy:
    def classify(self, data_kind):
        sensitive = {"location", "microphone", "camera", "biometric"}
        return "sensitive" if data_kind in sensitive else "normal"
