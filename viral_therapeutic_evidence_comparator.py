"""DESI Infinity System - Viral Therapeutic Evidence Comparator (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class TherapeuticEvidence:
    evidence_id: str
    drug_id: str
    virus_id: str
    outcome_metric: str # e.g., "mortality_reduction"
    effect_size: float # e.g., 0.3 (30% reduction)
    confidence_interval: tuple[float, float]

    def __post_init__(self) -> None:
        if not self.evidence_id or not self.drug_id:
            raise ValueError("IDs required")

class TherapeuticComparator:
    def __init__(self) -> None:
        self._evidence: Dict[str, TherapeuticEvidence] = {}

    def add(self, ev: TherapeuticEvidence) -> None:
        if ev.evidence_id in self._evidence:
            raise ValueError(f"duplicate evidence_id: {ev.evidence_id}")
        self._evidence[ev.evidence_id] = ev

    def compare_by_metric(self, virus_id: str, metric: str) -> List[TherapeuticEvidence]:
        matches = [e for e in self._evidence.values() if e.virus_id == virus_id and e.outcome_metric == metric]
        return sorted(matches, key=lambda x: x.effect_size, reverse=True)

    def most_effective(self, virus_id: str, metric: str) -> TherapeuticEvidence | None:
        ranked = self.compare_by_metric(virus_id, metric)
        return ranked[0] if ranked else None

def self_test() -> bool:
    comp = TherapeuticComparator()
    comp.add(TherapeuticEvidence("E1", "Paxlovid", "VS_sars2", "hospitalization_reduction", 0.89, (0.83, 0.94)))
    comp.add(TherapeuticEvidence("E2", "Molnupiravir", "VS_sars2", "hospitalization_reduction", 0.30, (0.10, 0.50)))
    
    ranked = comp.compare_by_metric("VS_sars2", "hospitalization_reduction")
    assert len(ranked) == 2
    assert ranked[0].drug_id == "Paxlovid"
    assert comp.most_effective("VS_sars2", "hospitalization_reduction").drug_id == "Paxlovid"
    print("viral_therapeutic_evidence_comparator: OK")
    return True

if __name__ == "__main__":
    self_test()
