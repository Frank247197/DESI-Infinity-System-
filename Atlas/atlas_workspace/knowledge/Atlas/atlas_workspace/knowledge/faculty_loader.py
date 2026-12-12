from pathlib import Path
import json


def load_faculty(roster_path: str = "Atlas/atlas_workspace/knowledge/faculty_roster.json") -> dict:
    data = json.loads(Path(roster_path).read_text(encoding="utf-8"))
    for prof in data.get("professors", []):
        if not prof.get("portrait"):
            raise ValueError(f"Missing portrait path for {prof.get('name')}")
    return data
