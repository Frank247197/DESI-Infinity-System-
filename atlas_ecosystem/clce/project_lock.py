
"""Controlled project editing locks."""

from threading import RLock
from datetime import datetime, timezone, timedelta


class ProjectLockManager:
    def __init__(self, lease_seconds: int = 900):
        if lease_seconds < 1:
            raise ValueError("Lease duration must be positive.")

        self.lease_seconds = lease_seconds
        self._locks = {}
        self._guard = RLock()

    @staticmethod
    def _now():
        return datetime.now(timezone.utc)

    def acquire(self, project_id: str, actor: str) -> bool:
        if not project_id or not actor:
            raise ValueError("Project ID and actor are required.")

        with self._guard:
            current = self._locks.get(project_id)

            if current:
                expires = datetime.fromisoformat(current["expires_at"])
                if expires > self._now():
                    return current["actor"] == actor

            expiry = self._now() + timedelta(
                seconds=self.lease_seconds
            )
            self._locks[project_id] = {
                "actor": actor,
                "acquired_at": self._now().isoformat(),
                "expires_at": expiry.isoformat(),
            }
            return True

    def release(self, project_id: str, actor: str) -> bool:
        with self._guard:
            current = self._locks.get(project_id)

            if not current or current["actor"] != actor:
                return False

            del self._locks[project_id]
            return True

    def owner(self, project_id: str) -> str | None:
        with self._guard:
            current = self._locks.get(project_id)
            if not current:
                return None

            if datetime.fromisoformat(
                current["expires_at"]
            ) <= self._now():
                del self._locks[project_id]
                return None

            return current["actor"]
