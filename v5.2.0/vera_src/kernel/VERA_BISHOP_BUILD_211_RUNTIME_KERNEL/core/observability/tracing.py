from contextlib import contextmanager
import time
import uuid

@contextmanager
def span(name: str):
    trace_id = uuid.uuid4().hex
    started = time.time()
    try:
        yield {"name": name, "trace_id": trace_id, "started": started}
    finally:
        _ = time.time() - started
