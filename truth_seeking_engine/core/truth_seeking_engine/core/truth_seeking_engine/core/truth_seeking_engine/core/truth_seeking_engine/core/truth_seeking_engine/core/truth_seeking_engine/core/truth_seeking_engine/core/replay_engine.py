"""DESI∞ INFINITY SYSTEM V6.2.0 — Deterministic verification trace digest."""

import hashlib
import json
from typing import Any, Dict, List


def compute_trace_digest(steps: List[Dict[str, Any]]) -> str:
    payload = json.dumps(steps, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()
