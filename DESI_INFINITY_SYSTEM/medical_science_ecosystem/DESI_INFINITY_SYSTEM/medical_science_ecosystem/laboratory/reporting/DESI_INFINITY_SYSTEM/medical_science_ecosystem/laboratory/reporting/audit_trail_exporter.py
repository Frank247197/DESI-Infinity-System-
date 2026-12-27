"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Privacy-aware audit record serializer for MedicalAuditLogger outputs.
"""

import json
from typing import Any, Dict, Iterable, List


def export_audit_records(records: Iterable[Dict[str, Any]], redact_keys: Iterable[str] = ("patient_id", "mrn")) -> str:
    blocked = {k.lower() for k in redact_keys}
    sanitized: List[Dict[str, Any]] = []
    for rec in records:
        clean_rec = {
            k: ("[REDACTED]" if k.lower() in blocked else v)
            for k, v in rec.items()
        }
        clean_rec.setdefault("system", "DESI∞ INFINITY SYSTEM V6.2.0")
        clean_rec.setdefault("engine", "ATLAS Medical Intelligence")
        sanitized.append(clean_rec)
    return json.dumps(sanitized, indent=2)
