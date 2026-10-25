from pathlib import Path
import json
from .types import Event

class EventReplay:
    def record(self, path, events):
        Path(path).write_text(
            "\n".join(json.dumps(e.__dict__) for e in events), encoding="utf-8"
        )

    def load(self, path):
        return [Event(**json.loads(line)) for line in Path(path).read_text(encoding="utf-8").splitlines()]
