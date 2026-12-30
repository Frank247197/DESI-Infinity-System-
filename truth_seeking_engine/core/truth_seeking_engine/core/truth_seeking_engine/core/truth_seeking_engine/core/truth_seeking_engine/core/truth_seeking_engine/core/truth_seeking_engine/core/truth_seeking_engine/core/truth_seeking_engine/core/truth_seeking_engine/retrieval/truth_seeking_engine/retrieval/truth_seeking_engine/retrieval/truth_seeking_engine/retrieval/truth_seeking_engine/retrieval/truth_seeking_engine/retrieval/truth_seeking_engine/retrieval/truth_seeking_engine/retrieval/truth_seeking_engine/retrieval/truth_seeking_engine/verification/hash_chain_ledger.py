"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS truth-seeking hash-chained audit log."""

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class HashChainLedger:
    chain: List[Dict[str, str]] = field(default_factory=list)

    def append(self, event_type: str, payload: Dict[str, Any]) -> Dict[str, str]:
        prev_hash = self.chain[-1]["hash"] if self.chain else "GENESIS"
        canonical = json.dumps({"prev": prev_hash, "type": event_type, "payload": payload}, sort_keys=True, default=str)
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        entry = {"prev_hash": prev_hash, "event_type": event_type, "hash": digest}
        self.chain.append(entry)
        return entry

    def verify_integrity(self) -> bool:
        prev = "GENESIS"
        for entry in self.chain:
            if entry["prev_hash"] != prev or not entry["hash"]:
                return False
            prev = entry["hash"]
        return True
