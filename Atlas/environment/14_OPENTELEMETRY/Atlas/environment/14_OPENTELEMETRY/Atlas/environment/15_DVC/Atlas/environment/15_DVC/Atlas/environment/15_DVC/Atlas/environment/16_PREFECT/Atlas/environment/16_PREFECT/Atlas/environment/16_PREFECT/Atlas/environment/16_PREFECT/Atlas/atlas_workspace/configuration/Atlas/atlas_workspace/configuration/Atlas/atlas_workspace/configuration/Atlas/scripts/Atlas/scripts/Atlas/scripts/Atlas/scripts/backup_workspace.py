from pathlib import Path
import shutil


def main() -> None:
    src = Path("Atlas/atlas_workspace/configuration")
    dst = Path("Atlas/atlas_workspace/cache/config_backup")
    if src.exists():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    print("Atlas v6.2.0 config backup complete.")


if __name__ == "__main__":
    main()
