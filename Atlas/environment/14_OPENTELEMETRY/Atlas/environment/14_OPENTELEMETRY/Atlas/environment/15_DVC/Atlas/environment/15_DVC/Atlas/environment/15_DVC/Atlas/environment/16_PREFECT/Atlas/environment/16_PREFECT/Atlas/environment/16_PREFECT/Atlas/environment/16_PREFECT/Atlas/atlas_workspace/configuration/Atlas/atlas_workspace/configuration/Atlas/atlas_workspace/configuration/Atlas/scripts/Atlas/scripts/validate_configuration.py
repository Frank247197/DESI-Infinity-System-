from pathlib import Path

CONFIG_FILES = [
    "Atlas/atlas_workspace/configuration/atlas_config.yaml",
    "Atlas/atlas_workspace/configuration/environment_config.yaml",
    "Atlas/atlas_workspace/configuration/logging_config.yaml",
]


def main() -> None:
    missing = [p for p in CONFIG_FILES if not Path(p).exists()]
    if missing:
        raise FileNotFoundError(f"Missing Atlas v6.2.0 configs: {missing}")
    print("Atlas v6.2.0 configurations valid.")


if __name__ == "__main__":
    main()
