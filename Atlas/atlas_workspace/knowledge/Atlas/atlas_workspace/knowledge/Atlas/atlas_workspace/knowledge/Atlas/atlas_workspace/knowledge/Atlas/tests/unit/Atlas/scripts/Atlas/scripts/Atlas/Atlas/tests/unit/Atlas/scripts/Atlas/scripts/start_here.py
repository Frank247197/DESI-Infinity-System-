from pathlib import Path

REQUIRED_DIRS = [
    "Atlas/atlas_workspace/cache/faculty_portraits",
    "Atlas/atlas_workspace/knowledge",
    "Atlas/scripts",
    "Atlas/tests/unit",
]


def main() -> None:
    for folder in REQUIRED_DIRS:
        Path(folder).mkdir(parents=True, exist_ok=True)
    print("Atlas v6.2.0 starter folders ready. Drop cropped portraits into:")
    print("  Atlas/atlas_workspace/cache/faculty_portraits")


if __name__ == "__main__":
    main()
