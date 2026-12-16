from pathlib import Path
from .registry import ResourceRegistry

def run_healthcheck(manifest_path: str | Path) -> dict:
    path = Path(manifest_path)
    registry = ResourceRegistry(path)
    records = registry.list()
    return {"ok": True, "manifest_exists": path.exists(),
            "resource_count": len(records), "version": "6.2.0"}
