
"""Coordinates controlled project-state synchronization."""

from copy import deepcopy
from threading import RLock


class SynchronizationManager:
    def __init__(self):
        self._replicas = {}
        self._lock = RLock()

    def publish(
        self,
        project_id: str,
        laboratory_id: str,
        state: dict,
        version: int,
    ) -> None:
        if not project_id or not laboratory_id or version < 1:
            raise ValueError("Invalid synchronization metadata.")

        with self._lock:
            replicas = self._replicas.setdefault(project_id, {})
            existing = replicas.get(laboratory_id)

            if existing and version < existing["version"]:
                raise ValueError("Stale project version rejected.")

            replicas[laboratory_id] = {
                "version": version,
                "state": deepcopy(state),
            }

    def retrieve(
        self,
        project_id: str,
        laboratory_id: str,
    ) -> dict | None:
        with self._lock:
            replica = self._replicas.get(
                project_id, {}
            ).get(laboratory_id)

            return deepcopy(replica) if replica else None

    def compare_versions(self, project_id: str) -> dict:
        with self._lock:
            replicas = self._replicas.get(project_id, {})
            return {
                lab_id: data["version"]
                for lab_id, data in replicas.items()
            }

    def remove_replica(
        self,
        project_id: str,
        laboratory_id: str,
    ) -> bool:
        with self._lock:
            replicas = self._replicas.get(project_id, {})
            return replicas.pop(laboratory_id, None) is not None
