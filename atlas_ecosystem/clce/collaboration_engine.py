
"""Project collaboration and participant coordination."""

from threading import RLock
from datetime import datetime, timezone


class CollaborationEngine:
    def __init__(self):
        self._members = {}
        self._lock = RLock()

    def add_member(
        self,
        project_id: str,
        actor: str,
        role: str,
        laboratory_id: str,
    ) -> None:
        if not all([project_id, actor, role, laboratory_id]):
            raise ValueError("All participant fields are required.")

        with self._lock:
            members = self._members.setdefault(project_id, {})
            members[actor] = {
                "actor": actor,
                "role": role,
                "laboratory_id": laboratory_id,
                "joined_at": datetime.now(
                    timezone.utc
                ).isoformat(),
                "active": True,
            }

    def remove_member(self, project_id: str, actor: str) -> bool:
        with self._lock:
            members = self._members.get(project_id, {})
            return members.pop(actor, None) is not None

    def get_members(self, project_id: str) -> list[dict]:
        with self._lock:
            return [
                dict(member)
                for member in self._members.get(project_id, {}).values()
            ]

    def set_member_status(
        self,
        project_id: str,
        actor: str,
        active: bool,
    ) -> None:
        with self._lock:
            member = self._members.get(project_id, {}).get(actor)
            if member is None:
                raise KeyError("Project participant not found.")
            member["active"] = bool(active)

    def is_member(self, project_id: str, actor: str) -> bool:
        with self._lock:
            member = self._members.get(project_id, {}).get(actor)
            return bool(member and member["active"])
