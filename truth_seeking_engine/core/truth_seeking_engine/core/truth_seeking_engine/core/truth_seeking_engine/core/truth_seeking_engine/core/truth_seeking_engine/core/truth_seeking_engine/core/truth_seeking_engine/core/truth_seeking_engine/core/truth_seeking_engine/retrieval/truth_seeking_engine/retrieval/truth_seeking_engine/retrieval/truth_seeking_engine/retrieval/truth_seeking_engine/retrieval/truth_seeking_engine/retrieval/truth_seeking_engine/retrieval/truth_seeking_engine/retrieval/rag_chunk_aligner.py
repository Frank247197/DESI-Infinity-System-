"""DESI∞ INFINITY SYSTEM V6.2.0 — Lexical overlap check between claim and excerpt."""

from typing import Dict


def overlap_ratio(claim: str, excerpt: str) -> Dict[str, object]:
    claim_tokens = {w.strip(".,!?").lower() for w in claim.split() if len(w) > 3}
    excerpt_tokens = {w.strip(".,!?").lower() for w in excerpt.split() if len(w) > 3}
    if not claim_tokens:
        return {"overlap": 0.0, "grounded": False}
    ratio = len(claim_tokens & excerpt_tokens) / len(claim_tokens)
    return {"overlap": round(ratio, 4), "grounded": ratio >= 0.35}
