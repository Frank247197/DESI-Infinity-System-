"""DESI∞ INFINITY SYSTEM V6.2.0 — Collapses echo-chamber duplicates by URL/hash."""

from typing import Dict, Iterable, List


def deduplicate_evidence(records: Iterable[Dict[str, str]]) -> List[Dict[str, str]]:
    seen = set()
    unique: List[Dict[str, str]] = []
    for rec in records:
        key = (rec.get("canonical_url", "").strip().lower(), rec.get("digest", "").strip().lower())
        if key in seen:
            continue
        seen.add(key)
        unique.append(rec)
    return unique
