"""DESI∞ INFINITY SYSTEM V6.2.0 — Splits compound assertions into atomic checks."""

import hashlib
from typing import List

from truth_seeking_engine.core.claim_schema import AtomicClaim


def decompose_text(text: str, domain: str = "general") -> List[AtomicClaim]:
    parts = [p.strip() for p in text.replace(";", ".").split(".") if p.strip()]
    claims: List[AtomicClaim] = []
    for idx, part in enumerate(parts):
        digest = hashlib.sha256(f"{domain}:{idx}:{part}".encode("utf-8")).hexdigest()[:12]
        claims.append(AtomicClaim(claim_id=f"clm_{digest}", statement=part, domain=domain))
    return claims
