from pathlib import Path
from .registry import ResourceRegistry

def export_manifest(registry: ResourceRegistry, destination: str | Path) -> Path:
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    import json
    target.write_text(json.dumps([r.to_dict() for r in registry.list()],
                                 indent=2, ensure_ascii=False), encoding="utf-8")
    return target
