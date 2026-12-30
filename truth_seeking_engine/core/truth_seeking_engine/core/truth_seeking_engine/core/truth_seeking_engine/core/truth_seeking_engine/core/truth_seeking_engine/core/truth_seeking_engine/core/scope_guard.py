"""DESI∞ INFINITY SYSTEM V6.2.0 — Detects unqualified generalizations and scope drift."""

from typing import Dict, Sequence

_SWEEP_TERMS = ("always", "never", "everyone", "no one", "proven fact", "100%")


def audit_scope(statement: str, qualifiers: Sequence[str] = ()) -> Dict[str, object]:
    lowered = statement.lower()
    hits = [t for t in _SWEEP_TERMS if t in lowered]
    return {
        "overbroad": bool(hits) and not qualifiers,
        "trigger_terms": hits,
        "qualifiers_present": len(qualifiers),
    }
