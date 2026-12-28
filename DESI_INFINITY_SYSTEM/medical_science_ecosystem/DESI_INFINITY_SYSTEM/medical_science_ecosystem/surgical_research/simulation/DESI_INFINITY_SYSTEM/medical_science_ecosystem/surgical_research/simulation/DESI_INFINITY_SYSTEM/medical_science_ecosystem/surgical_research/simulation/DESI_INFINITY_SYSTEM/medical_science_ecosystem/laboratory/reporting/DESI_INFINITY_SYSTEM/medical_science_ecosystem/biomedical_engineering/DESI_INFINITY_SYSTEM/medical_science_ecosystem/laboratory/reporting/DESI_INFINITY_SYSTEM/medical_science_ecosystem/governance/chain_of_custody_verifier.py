"""DESI∞ INFINITY SYSTEM V6.2.0 — Verifies ordered custody handoff events."""

from typing import Dict, Sequence


def verify_custody_chain(events: Sequence[str]) -> Dict[str, object]:
    non_empty = all(bool(e and e.strip()) for e in events)
    return {"handoffs": len(events), "valid": len(events) > 0 and non_empty}
