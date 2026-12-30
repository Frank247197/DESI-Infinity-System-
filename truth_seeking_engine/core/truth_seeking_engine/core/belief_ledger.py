"""DESI∞ INFINITY SYSTEM V6.2.0 — Append-only epistemic belief ledger."""

from dataclasses import dataclass, field
from typing import Dict, List

from truth_seeking_engine.core.claim_schema import AtomicClaim, EpistemicStatus


@dataclass
class BeliefLedger:
    claims: Dict[str, AtomicClaim] = field(default_factory=dict)
    history: List[Dict[str, str]] = field(default_factory=list)

    def upsert(self, claim: AtomicClaim, reason: str = "update") -> None:
        self.claims[claim.claim_id] = claim
        self.history.append({"claim_id": claim.claim_id, "status": claim.status.value, "reason": reason})

    def contested_claims(self) -> List[AtomicClaim]:
        return [c for c in self.claims.values() if c.status == EpistemicStatus.CONTESTED]
