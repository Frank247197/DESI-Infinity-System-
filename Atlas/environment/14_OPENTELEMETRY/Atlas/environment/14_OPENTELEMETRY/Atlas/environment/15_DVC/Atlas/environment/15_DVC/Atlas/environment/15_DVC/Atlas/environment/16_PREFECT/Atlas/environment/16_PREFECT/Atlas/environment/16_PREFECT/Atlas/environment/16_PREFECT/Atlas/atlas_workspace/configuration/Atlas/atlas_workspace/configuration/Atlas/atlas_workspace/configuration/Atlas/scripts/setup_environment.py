from pathlib import Path

DIRS = [
    "Atlas/atlas_workspace/logs/system_logs",
    "Atlas/atlas_workspace/logs/error_logs",
    "Atlas/atlas_workspace/logs/audit_logs",
    "Atlas/atlas_workspace/logs/recovery_logs",
    "Atlas/atlas_workspace/cache",
]


def main() -> None:
    for d in DIRS:
        Path(d).mkdir(parents=True, exist_ok=True)
    print("Atlas v6.2.0 workspace directories ready.")


if __name__ == "__main__":
    main()
