
"""Project version history and immutable revision records."""

from copy import deepcopy
from datetime import datetime, timezone
from threading import RLock
from uuid import uuid4


class ProjectVersionControl:
    def __init__(self):
        self._versions = {}
        self._lock = RLock()

    def commit(
        self,
        project_id: str,
        state: dict,
        actor: str,
        message: str,
    ) -> dict:
        if not all([project_id, actor, message]):
            raise ValueError("Commit information is incomplete.")

        with self._lock:
            history = self._versions.setdefault(project_id, [])
            revision = {
                "revision_id": f"REV-{uuid4().hex[:12].upper()}",
                "number": len(history) + 1,
                "project_id": project_id,
                "actor": actor,
                "message": message,
                "created_at": datetime.now(
                    timezone.utc
                ).isoformat(),
                "state": deepcopy(state),
            }
            history.append(revision)
            return deepcopy(revision)

    def history(self, project_id: str) -> list[dict]:
        with self._lock:
            return deepcopy(self._versions.get(project_id, []))

    def get_revision(
        self,
        project_id: str,
        revision_number: int,
    ) -> dict | None:
        with self._lock:
            history = self._versions.get(project_id, [])
            if revision_number < 1 or revision_number > len(history):
                return None
            return deepcopy(history[revision_number - 1])

    def latest(self, project_id: str) -> dict | None:
        with self._lock:
            history = self._versions.get(project_id, [])
            return deepcopy(history[-1]) if history else None
