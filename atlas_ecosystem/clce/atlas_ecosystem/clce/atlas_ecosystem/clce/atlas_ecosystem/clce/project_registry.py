"""Central registry for CLCE project identities."""

from threading import RLock
from .contracts import ProjectRecord, ProjectStatus
from .project_identity import ProjectIdentity


class ProjectRegistry:
    def __init__(self):
        self._projects: dict[str, ProjectRecord] = {}
        self._lock = RLock()

    def register(self, identity: ProjectIdentity) -> ProjectRecord:
        if not identity.validate():
            raise ValueError("Invalid project identity.")

        with self._lock:
            if identity.project_id in self._projects:
                raise ValueError("Project already registered.")

            record = ProjectRecord(
                project_id=identity.project_id,
                name=identity.name,
                origin_lab=identity.origin_lab,
                current_lab=identity.origin_lab,
            )
            self._projects[identity.project_id] = record
            return record

    def get(self, project_id: str) -> ProjectRecord | None:
        with self._lock:
            return self._projects.get(project_id)

    def update_location(self, project_id: str, laboratory_id: str):
        with self._lock:
            record = self._projects.get(project_id)
            if record is None:
                raise KeyError("Project not found.")

            record.current_lab = laboratory_id
            record.version += 1

    def set_status(self, project_id: str, status: ProjectStatus):
        with self._lock:
            record = self._projects.get(project_id)
            if record is None:
                raise KeyError("Project not found.")
            record.status = status

    def list_projects(self) -> list[ProjectRecord]:
        with self._lock:
            return list(self._projects.values())
