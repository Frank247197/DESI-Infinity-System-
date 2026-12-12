from pathlib import Path
import json


class FacultyVoiceResolver:
    def __init__(self, map_path: str = "Atlas/atlas_workspace/knowledge/faculty_voice_map.json"):
        self.version = "v6.2.0"
        self.map_path = Path(map_path)

    def resolve(self, prof_id: int) -> dict[str, object]:
        data = json.loads(self.map_path.read_text(encoding="utf-8"))
        entry = data.get("voices", {}).get(str(prof_id))
        if not entry:
            raise KeyError(f"No unique voice configured for professor id={prof_id}")
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "engine": data.get("default_engine", "edge-tts"),
            "voice_id": entry["voice_id"],
            "pitch": entry.get("pitch", "+0Hz"),
            "rate": entry.get("rate", "+0%"),
        }
