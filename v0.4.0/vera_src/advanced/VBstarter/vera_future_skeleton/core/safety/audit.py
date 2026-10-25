from dataclasses import dataclass
import time

@dataclass
class AuditRecord:
    action: str
    subject: str
    timestamp: float = time.time()

class AuditLog:
    def __init__(self):
        self.records = []

    def record(self, action, subject):
        self.records.append(AuditRecord(action, subject))
