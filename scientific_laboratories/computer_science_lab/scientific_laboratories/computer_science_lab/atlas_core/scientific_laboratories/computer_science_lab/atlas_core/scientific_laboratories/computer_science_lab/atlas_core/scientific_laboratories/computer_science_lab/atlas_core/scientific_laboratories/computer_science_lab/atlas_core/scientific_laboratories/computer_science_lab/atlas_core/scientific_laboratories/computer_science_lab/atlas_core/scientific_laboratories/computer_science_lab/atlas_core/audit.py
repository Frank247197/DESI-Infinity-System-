
"""Append-only in-memory audit records."""

from dataclasses import dataclass
from datetime import datetime, timezone
from threading import RLock


@dataclass(frozen=True)
class AuditRecord:
    action: str
    actor: str
    detail: str
    timestamp: str


class AuditLog:
    def __init__(self):
        self._records = []
        self._lock = RLock()

    def record(self, action, actor, detail=""):
        if not action or not actor:
            raise ValueError("Action and actor are required")

        item = AuditRecord(
            action=str(action),
            actor=str(actor),
            detail=str(detail),
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

        with self._lock:
            self._records.append(item)

        return item

    def read(self):
        with self._lock:
            return tuple(self._records)

    def count(self):
        with self._lock:
            return len(self._records)


def self_test():
    log = AuditLog()
    log.record("START", "ATLAS", "Core initialized")
    assert log.count() == 1
    print("audit: OK")
    return True


if __name__ == "__main__":
    self_test()
