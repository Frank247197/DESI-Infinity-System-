from pathlib import Path
import json


class FacultyRegistry:
    def __init__(self, path: str = "Atlas/atlas_workspace/knowledge/faculty_roster.json"):
        self.version = "v6.2.0"
        self.path = Path(path)

    def all_faculty(self) -> list[dict]:
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return data.get("professors", [])

    def get_by_id(self, prof_id: int) -> dict | None:
        return next((p for p in self.all_faculty() if p.get("id") == prof_id), None)
