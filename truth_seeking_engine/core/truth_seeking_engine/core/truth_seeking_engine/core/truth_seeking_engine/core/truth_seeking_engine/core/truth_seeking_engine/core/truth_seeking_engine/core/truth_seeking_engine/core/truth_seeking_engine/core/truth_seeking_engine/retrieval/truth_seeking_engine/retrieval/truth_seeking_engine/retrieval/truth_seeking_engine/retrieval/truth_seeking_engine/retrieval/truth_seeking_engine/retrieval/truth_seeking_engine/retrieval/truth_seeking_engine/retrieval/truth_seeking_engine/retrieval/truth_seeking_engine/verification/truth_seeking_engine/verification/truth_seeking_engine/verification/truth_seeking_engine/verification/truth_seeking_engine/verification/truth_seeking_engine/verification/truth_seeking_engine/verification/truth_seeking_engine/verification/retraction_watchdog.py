"""DESI∞ INFINITY SYSTEM V6.2.0 — Auto-demotes claims hit by errata or retractions."""

from typing import Dict, Iterable, List


def scan_for_retractions(claim_ids: Iterable[str], retracted_ids: Iterable[str]) -> Dict[str, object]:
    revoked = {r.strip() for r in retracted_ids}
    demoted: List[str] = sorted({c.strip() for c in claim_ids if c.strip() in revoked})
    return {
        "demoted_claims": demoted,
        "demoted_count": len(demoted),
        "target_status": "time_sensitive_stale" if demoted else "unchanged",
    }
