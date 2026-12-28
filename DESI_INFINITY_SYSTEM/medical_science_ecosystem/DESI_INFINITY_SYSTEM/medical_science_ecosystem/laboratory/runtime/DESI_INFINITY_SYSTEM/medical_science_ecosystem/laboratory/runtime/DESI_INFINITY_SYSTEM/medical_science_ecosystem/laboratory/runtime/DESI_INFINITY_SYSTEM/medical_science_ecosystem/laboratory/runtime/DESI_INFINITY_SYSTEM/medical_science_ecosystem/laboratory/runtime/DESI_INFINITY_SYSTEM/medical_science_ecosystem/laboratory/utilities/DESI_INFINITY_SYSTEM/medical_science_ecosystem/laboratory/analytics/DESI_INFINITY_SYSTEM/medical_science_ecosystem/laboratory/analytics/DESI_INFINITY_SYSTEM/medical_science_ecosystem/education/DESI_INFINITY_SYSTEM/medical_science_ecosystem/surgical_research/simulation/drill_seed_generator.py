"""DESI∞ INFINITY SYSTEM V6.2.0 — Deterministic seed builder for lab drills."""

import hashlib


def build_drill_seed(scenario_id: str, attempt: int) -> int:
    digest = hashlib.sha256(f"{scenario_id}:{attempt}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16)
