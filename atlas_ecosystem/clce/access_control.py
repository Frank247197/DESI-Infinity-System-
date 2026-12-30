
"""Role-based access control for CLCE operations."""

from enum import Enum
from threading import RLock


class Role(str, Enum):
    ADMIN = "admin"
    RESEARCHER = "researcher"
    REVIEWER = "reviewer"
    VIEWER = "viewer"


PERMISSIONS = {
    Role.ADMIN: {"read", "write", "transfer", "delete", "manage"},
    Role.RESEARCHER: {"read", "write", "transfer"},
    Role.REVIEWER: {"read", "review"},
    Role.VIEWER: {"read"},
}


class AccessController:
    def __init__(self):
        self._assignments = {}
        self._lock = RLock()

    def assign(self, actor: str, project_id: str, role: Role) -> None:
        if not actor or not project_id:
            raise ValueError("Actor and project ID are required.")

        with self._lock:
            self._assignments[(actor, project_id)] = Role(role)

    def revoke(self, actor: str, project_id: str) -> bool:
        with self._lock:
            return self._assignments.pop(
                (actor, project_id), None
            ) is not None

    def allowed(
        self,
        actor: str,
        project_id: str,
        permission: str,
    ) -> bool:
        with self._lock:
            role = self._assignments.get((actor, project_id))
            return bool(
                role and permission in PERMISSIONS.get(role, set())
            )

    def require(
        self,
        actor: str,
        project_id: str,
        permission: str,
    ) -> None:
        if not self.allowed(actor, project_id, permission):
            raise PermissionError(
                f"Access denied: {permission} on {project_id}"
            )
