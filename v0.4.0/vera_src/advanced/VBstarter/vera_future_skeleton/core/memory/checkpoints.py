import json
from pathlib import Path

class CheckpointManager:
    def save(self, state, path):
        Path(path).write_text(json.dumps(state, indent=2), encoding="utf-8")

    def load(self, path):
        return json.loads(Path(path).read_text(encoding="utf-8"))
