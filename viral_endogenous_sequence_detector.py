"""DESI Infinity System - Viral Endogenous Sequence Detector (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class EveHit:
    hit_id: str
    virus_family: str
    human_chromosome: str
    integration_start: int
    integration_end: int
    sequence_identity_pct: float

    def __post_init__(self) -> None:
        if not self.hit_id or not self.virus_family:
            raise ValueError("hit_id and virus_family required")
        if self.integration_start < 0 or self.integration_end <= self.integration_start:
            raise ValueError("Invalid integration coordinates")
        if not (0.0 <= self.sequence_identity_pct <= 100.0):
            raise ValueError("Identity must be 0-100")

class EndogenousDetector:
    def __init__(self) -> None:
        self._hits: Dict[str, EveHit] = {}

    def add(self, hit: EveHit) -> None:
        if hit.hit_id in self._hits:
            raise ValueError(f"duplicate hit_id: {hit.hit_id}")
        self._hits[hit.hit_id] = hit

    def high_identity_hits(self, min_pct: float = 85.0) -> List[EveHit]:
        return [h for h in self._hits.values() if h.sequence_identity_pct >= min_pct]

    def by_family(self, family: str) -> List[EveHit]:
        return [h for h in self._hits.values() if h.virus_family == family]

def self_test() -> bool:
    detector = EndogenousDetector()
    detector.add(EveHit("E1", "HERV-K", "chr1", 1000, 5000, 95.0))
    detector.add(EveHit("E2", "HERV-W", "chr7", 2000, 3000, 70.0))
    
    assert len(detector.high_identity_hits(85.0)) == 1
    assert len(detector.by_family("HERV-W")) == 1
    assert detector.high_identity_hits(85.0)[0].hit_id == "E1"
    print("viral_endogenous_sequence_detector: OK")
    return True

if __name__ == "__main__":
    self_test()
