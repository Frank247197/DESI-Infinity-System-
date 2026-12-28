
"""ATLAS development workspace identity manager."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from threading import RLock
from .errors import WorkspaceError


@dataclass
class Workspace:
    workspace_id: str
    name: str
    owner: str
    created_at: str = field(
        default_factory=lambda: datetime.now(
            timezone.utc
        ).isoformat()
    )
    metadata: dict = field(default_factory=dict)


class WorkspaceManager:
    def __init__(self):
        self._workspaces = {}
        self._lock = RLock()

    def create(self, workspace_id, name, owner):
        if not all((workspace_id, name, owner)):
            raise WorkspaceError("Workspace fields are required")

        with self._lock:
            if workspace_id in self._workspaces:
                raise WorkspaceError("Workspace already exists")

            workspace = Workspace(workspace_id, name, owner)
            self._workspaces[workspace_id] = workspace
            return workspace

    def get(self, workspace_id):
        with self._lock:
            if workspace_id not in self._workspaces:
                raise WorkspaceError("Workspace not found")
            return self._workspaces[workspace_id]

    def list_all(self):
        with self._lock:
            return tuple(self._workspaces.values())


def self_test():
    manager = WorkspaceManager()
    manager.create("WS-001", "Core Project", "ATLAS")
    assert manager.get("WS-001").name == "Core Project"
    print("workspace: OK")
    return True


if __name__ == "__main__":
    self_test()
