"""DESI∞ INFINITY SYSTEM V6.2.0 — Truth-Seeking Engine claim contracts."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class EpistemicStatus(str, Enum):
    VERIFIED = "verified"
    CONTESTED = "contested"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    REFUTED = "refuted"
    TIME_SENSITIVE_STALE = "time_sensitive_stale"


@dataclass
class AtomicClaim:
    claim_id: str
    statement: str
    domain: str = "general"
    evidence_ids: List[str] = field(default_factory=list)
    confidence: float = 0.0
    status: EpistemicStatus = EpistemicStatus.INSUFFICIENT_EVIDENCE
    metadata: Dict[str, object] = field(default_factory=dict)
