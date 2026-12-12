from pathlib import Path
from wiring_pipeline import AtlasWiringPipeline

REQUIRED = [
    "Atlas/desi_master_core.py",
    "Atlas/api_server.py",
    "Atlas/ai_evaluator.py",
    "Atlas/wiring_pipeline.py",
    "Atlas/wiring_routes.py",
]


def main() -> None:
    missing = [p for p in REQUIRED if not Path(p).exists()]
    if missing:
        raise FileNotFoundError(f"Missing files: {missing}")
    out = AtlasWiringPipeline().run_task("Wiring readiness check")
    print(f"Ready: {out['ai']} {out['version']} -> {out['evaluation']['passed']}")


if __name__ == "__main__":
    main()
