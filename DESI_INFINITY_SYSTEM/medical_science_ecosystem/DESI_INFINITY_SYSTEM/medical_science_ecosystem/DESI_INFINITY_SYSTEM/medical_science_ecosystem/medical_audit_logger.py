from datetime import datetime, timezone
from pathlib import Path
import json


class MedicalAuditLogger:
    def __init__(self, log_path: str = "DESI_INFINITY_SYSTEM/medical_science_ecosystem/medical_data/source_registry/audit_trail.jsonl"):
        self.version = "V6.2.0"
        self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def record(self, actor: str, action: str, domain: str, evidence_tier: str, metadata: dict[str, object] | None = None) -> dict[str, object]:
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "version": self.version,
            "actor": actor,
            "action": action,
            "domain": domain,
            "evidence_tier": evidence_tier,
            "metadata": metadata or {},
        }
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry) + "\n")
        return entry
