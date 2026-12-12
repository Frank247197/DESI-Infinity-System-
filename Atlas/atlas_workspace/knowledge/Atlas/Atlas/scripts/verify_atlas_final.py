from pathlib import Path

REQUIRED_FILES = [
    "Atlas/app_main.py",
    "Atlas/lecture_board_routes.py",
    "Atlas/atlas_workspace/knowledge/atlas_registry.py",
    "Atlas/atlas_workspace/knowledge/lecture_board_engine.py",
    "Atlas/atlas_workspace/knowledge/lecture_session_sync.py",
    "Atlas/scripts/build_104_roster.py",
]


def main() -> None:
    missing = [f for f in REQUIRED_FILES if not Path(f).exists()]
    if missing:
        print("Missing files:", missing)
    else:
        print("Atlas v6.2.0 final structure verified: all core modules present.")


if __name__ == "__main__":
    main()
