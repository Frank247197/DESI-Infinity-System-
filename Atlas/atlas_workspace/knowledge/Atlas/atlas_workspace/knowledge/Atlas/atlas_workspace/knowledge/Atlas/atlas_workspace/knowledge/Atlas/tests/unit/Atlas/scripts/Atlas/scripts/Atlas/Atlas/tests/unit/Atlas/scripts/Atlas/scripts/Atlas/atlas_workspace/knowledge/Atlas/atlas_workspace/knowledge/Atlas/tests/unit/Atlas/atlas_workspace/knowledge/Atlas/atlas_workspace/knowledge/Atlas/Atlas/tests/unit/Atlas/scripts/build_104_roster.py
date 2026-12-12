from pathlib import Path
import json


def build_roster(total: int = 104, out_path: str = "Atlas/atlas_workspace/knowledge/faculty_roster.json") -> Path:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    professors = [
        {
            "id": i,
            "pdf_page": i,
            "name": f"Faculty Member {i}",
            "specialty": "General",
            "portrait": f"assets/faculty/prof_{i:03d}.png",
        }
        for i in range(1, total + 1)
    ]
    payload = {"ai": "Atlas", "version": "v6.2.0", "total_profiles": total, "professors": professors}
    dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return dest


if __name__ == "__main__":
    p = build_104_roster()
    print(f"Wrote 104-profile roster to {p}")
