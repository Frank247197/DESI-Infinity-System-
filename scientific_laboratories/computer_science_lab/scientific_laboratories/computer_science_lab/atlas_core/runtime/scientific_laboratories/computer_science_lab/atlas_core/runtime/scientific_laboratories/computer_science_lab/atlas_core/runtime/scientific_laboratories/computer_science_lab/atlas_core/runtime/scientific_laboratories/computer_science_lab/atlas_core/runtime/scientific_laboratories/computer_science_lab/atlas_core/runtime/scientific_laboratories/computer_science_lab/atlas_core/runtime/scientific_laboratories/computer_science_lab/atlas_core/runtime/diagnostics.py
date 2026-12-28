
"""Structured runtime diagnostics."""

from datetime import datetime, timezone
from threading import RLock


class RuntimeDiagnostics:
    def __init__(self, capacity=500):
        if not isinstance(capacity, int) or capacity < 1:
            raise ValueError("capacity must be a positive integer.")

        self.capacity = capacity
        self._records = []
        self._lock = RLock()

    def record(self, level, message, component="runtime"):
        if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("Unsupported diagnostic level.")

        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": level,
            "component": str(component),
            "message": str(message),
        }

        with self._lock:
            self._records.append(entry)
            if len(self._records) > self.capacity:
                self._records.pop(0)

        return dict(entry)

    def recent(self, limit=50, level=None):
        if limit < 0:
            raise ValueError("limit cannot be negative.")

        with self._lock:
            records = self._records[:]

        if level is not None:
            records = [item for item in records if item["level"] == level]

        return records[-limit:] if limit else []

    def clear(self):
        with self._lock:
            self._records.clear()
