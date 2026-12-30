
"""Chronological project activity history."""

from datetime import datetime, timezone
from threading import RLock
from copy import deepcopy


class ActivityHistory:
    def __init__(self):
        self._events = {}
        self._lock = RLock()

    def append(
        self,
        project_id: str,
        event_type: str,
        actor: str,
        details: dict | None = None,
    ) -> dict:
        if not all([project_id, event_type, actor]):
            raise ValueError("Activity event fields are required.")

        event = {
            "project_id": project_id,
            "event_type": event_type,
            "actor": actor,
            "details": deepcopy(details or {}),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        with self._lock:
            self._events.setdefault(project_id, []).append(event)

        return deepcopy(event)

    def get_history(
        self,
        project_id: str,
        limit: int | None = None,
    ) -> list[dict]:
        if limit is not None and limit < 0:
            raise ValueError("Limit cannot be negative.")

        with self._lock:
            events = deepcopy(self._events.get(project_id, []))

        return events if limit is None else events[-limit:] if limit else []

    def count(self, project_id: str) -> int:
        with self._lock:
            return len(self._events.get(project_id, []))
