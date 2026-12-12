from pathlib import Path
from atlas_workspace.knowledge.faculty_registry import FacultyRegistry


def main() -> None:
    members = FacultyRegistry().all_faculty()
    missing = [m["portrait"] for m in members if not Path(m["portrait"]).exists()]
    print(f"Atlas v6.2.0 faculty count: {len(members)} | Missing portraits: {len(missing)}")
    for item in missing:
        print("MISSING:", item)


if __name__ == "__main__":
    main()
