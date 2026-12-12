from pathlib import Path
import json


def sync_portraits(roster_path: str, portraits_dir: str) -> dict[str, int]:
    path = Path(roster_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    files = sorted(Path(portraits_dir).glob("*.png"))
    updated = 0
    for prof, file_path in zip(data.get("professors", []), files):
        prof["portrait"] = f"assets/faculty/{file_path.name}"
        updated += 1
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return {"updated": updated, "available_files": len(files)}
