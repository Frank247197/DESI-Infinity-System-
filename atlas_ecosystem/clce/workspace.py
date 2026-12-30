
"""Isolated project workspaces for participating laboratories."""

from pathlib import Path
from threading import RLock


class LaboratoryWorkspace:
    def __init__(self, root: str = "atlas_data/workspaces"):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    def create(self, project_id: str, laboratory_id: str) -> Path:
        if not project_id or not laboratory_id:
            raise ValueError("Project and laboratory IDs are required.")

        if any(
            Path(value).name != value or value in {".", ".."}
            for value in (project_id, laboratory_id)
        ):
            raise ValueError("Invalid workspace identifier.")

        path = (self.root / project_id / laboratory_id).resolve()

        if self.root not in path.parents:
            raise ValueError("Workspace path is not permitted.")

        with self._lock:
            path.mkdir(parents=True, exist_ok=True)

        return path

    def locate(self, project_id: str, laboratory_id: str) -> Path:
        path = (
            self.root / project_id / laboratory_id
        ).resolve()

        if self.root not in path.parents:
            raise ValueError("Workspace path is not permitted.")

        if not path.is_dir():
            raise FileNotFoundError("Workspace does not exist.")

        return path

    def list_laboratories(self, project_id: str) -> list[str]:
        project_path = (self.root / project_id).resolve()

        if self.root not in project_path.parents:
            raise ValueError("Invalid project path.")

        if not project_path.is_dir():
            return []

        return sorted(
            item.name for item in project_path.iterdir()
            if item.is_dir()
        )
