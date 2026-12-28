"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Deterministic snapshot hashing for ATLAS runtime checkpoints.
"""

import hashlib
import json
from typing import Any, Dict


def make_checkpoint(run_id: str, state: Dict[str, Any]) -> Dict[str, str]:
    encoded = json.dumps(state, sort_keys=True, default=str).encode("utf-8")
    digest = hashlib.sha256(encoded).hexdigest()
    return {"run_id": run_id, "digest": digest, "engine": "ATLAS"}
