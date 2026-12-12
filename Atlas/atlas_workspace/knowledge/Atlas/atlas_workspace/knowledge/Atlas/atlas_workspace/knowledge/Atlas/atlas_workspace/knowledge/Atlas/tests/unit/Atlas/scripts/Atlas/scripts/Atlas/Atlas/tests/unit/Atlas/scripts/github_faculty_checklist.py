from pathlib import Path


def main() -> None:
    targets = [
        Path("Atlas/atlas_workspace/knowledge/faculty_roster.json"),
        Path("Atlas/atlas_workspace/knowledge/faculty_voice_map.json"),
    ]
    for t in targets:
        print(f"{t}: {'OK' if t.exists() else 'MISSING'}")


if __name__ == "__main__":
    main()
