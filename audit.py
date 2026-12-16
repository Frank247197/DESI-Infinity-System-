from datetime import datetime, timezone
import json
from pathlib import Path

class AuditLog:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def record(self, action: str, resource_id: str = "", actor: str = "local-user",
               details: dict | None = None):
        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "action": action, "resource_id": resource_id,
            "actor": actor, "details": details or {}
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")
        return event
