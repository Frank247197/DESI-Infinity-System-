"""Maintains project state and creates recoverable snapshots."""

from copy import deepcopy
from threading import RLock
from typing import Any
from .contracts import utc_now


class ProjectStateManager:
    def __init__(self):
        self._states: dict[str, dict[str, Any]] = {}
        self._snapshots: dict[str, list[dict[str, Any]]] = {}
        self._lock = RLock()

    def save_state(self, project_id: str, state: dict[str, Any]) -> None:
        if not project_id:
            raise ValueError("Project ID is required.")

        with self._lock:
            self._states[project_id] = deepcopy(state)

    def get_state(self, project_id: str) -> dict[str, Any] | None:
        with self._lock:
            state = self._states.get(project_id)
            return deepcopy(state) if state is not None else None

    def create_snapshot(self, project_id: str) -> dict[str, Any]:
        with self._lock:
            if project_id not in self._states:
                raise KeyError("Project state does not exist.")

            snapshot = {
                "project_id": project_id,
                "created_at": utc_now(),
                "state": deepcopy(self._states[project_id]),
            }
            self._snapshots.setdefault(project_id, []).append(snapshot)
            return deepcopy(snapshot)

    def restore_snapshot(self, project_id: str, index: int = -1) -> None:
        with self._lock:
            snapshots = self._snapshots.get(project_id, [])
            if not snapshots:
                raise KeyError("No snapshots available.")

            self._states[project_id] = deepcopy(
                snapshots[index]["state"]
            )

    def list_snapshots(self, project_id: str) -> list[dict[str, Any]]:
        with self._lock:
            return deepcopy(self._snapshots.get(project_id, []))
