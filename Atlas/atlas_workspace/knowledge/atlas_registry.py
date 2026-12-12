from pathlib import Path
import json


class AtlasRegistry:
    def __init__(self, roster_path: str = "Atlas/atlas_workspace/knowledge/faculty_roster.json"):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.roster_path = Path(roster_path)
        self.total_faculty = 104
        self.cloth_rumple_ratio = 0.21

    def status(self) -> dict[str, object]:
        roster_exists = self.roster_path.exists()
        count = self.total_faculty
        if roster_exists:
            data = json.loads(self.roster_path.read_text(encoding="utf-8"))
            count = len(data.get("professors", []))
        return {
            "ai": self.ai_name,
            "version": self.version,
            "total_faculty": count,
            "motion_360": True,
            "cloth_rumple_ratio": self.cloth_rumple_ratio,
            "roster_ready": roster_exists,
        }
