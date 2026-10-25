class MetaCognition:
    def review(self, conclusion, confidence, evidence):
        return {
            "conclusion": conclusion,
            "confidence": confidence,
            "evidence_count": len(evidence),
            "needs_verification": confidence < 0.6,
        }
