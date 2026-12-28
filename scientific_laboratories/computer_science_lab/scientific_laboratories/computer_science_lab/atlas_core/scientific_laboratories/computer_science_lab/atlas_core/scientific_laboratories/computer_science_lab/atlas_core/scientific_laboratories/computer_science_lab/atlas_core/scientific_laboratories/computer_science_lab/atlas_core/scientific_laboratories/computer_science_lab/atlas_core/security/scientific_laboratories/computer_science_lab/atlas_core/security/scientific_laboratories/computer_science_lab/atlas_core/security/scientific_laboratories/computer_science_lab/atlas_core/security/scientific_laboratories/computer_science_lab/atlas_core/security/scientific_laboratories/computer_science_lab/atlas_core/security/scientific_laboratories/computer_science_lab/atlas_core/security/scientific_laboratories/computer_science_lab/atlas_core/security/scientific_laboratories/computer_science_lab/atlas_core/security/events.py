
"""Security event recording."""

from collections import deque
from datetime import datetime, timezone
from threading import RLock


class SecurityEventLog:
    def __init__(self, capacity=1000):
        if not isinstance(capacity, int) or capacity < 1:
            raise ValueError("Capacity must be positive.")

        self._events = deque(maxlen=capacity)
        self._lock = RLock()

    def record(self, event_type, identity=None, details=None):
        if not isinstance(event_type, str) or not event_type.strip():
            raise ValueError("Event type is required.")

        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "identity": identity,
            "details": details or {},
        }

        with self._lock:
            self._events.append(event)

        return dict(event)

    def recent(self, limit=100):
        if not isinstance(limit, int) or limit < 0:
            raise ValueError("Limit must be non-negative.")

        with self._lock:
            return [dict(event) for event in list(self._events)[-limit:]]

    def count(self):
        with self._lock:
            return len(self._events)
