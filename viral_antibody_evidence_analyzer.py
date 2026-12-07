"""DESI Infinity System - Viral Antibody Evidence Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

EVIDENCE_LEVELS = ("clinical_trial", "animal_model", "in_vitro", "predicted")

@dataclass
class AntibodyEvidence:
    antibody_id: str
    virus_id: str
    target_antigen: str
    isotype: str
    neutralization_potency: float # IC50 or similar normalized 0-1
    evidence_level: str

    def __post_init__(self) -> None:
        if not self.antibody_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.evidence_level not in EVIDENCE_LEVELS:
            raise ValueError(f"Invalid evidence level: {self.evidence_level}")
        if not (0.0 <= self.neutralization_potency <= 1.0):
            raise ValueError("Potency must be between 0 and 1")

class AntibodyAnalyzer:
    def __init__(self) -> None:
        self._evidence: Dict[str, AntibodyEvidence] = {}

    def add(self, evidence: AntibodyEvidence) -> None:
        if evidence.antibody_id in self._evidence:
            raise ValueError(f"duplicate antibody_id: {evidence.antibody_id}")
        self._evidence[evidence.antibody_id] = evidence

    def by_virus(self, virus_id: str) -> List[AntibodyEvidence]:
        return [e for e in self._evidence.values() if e.virus_id == virus_id]

    def strongly_neutralizing(self, virus_id: str, threshold: float = 0.9) -> List[AntibodyEvidence]:
        return [e for e in self.by_virus(virus_id) if e.neutralization_potency >= threshold]

    def by_evidence_level(self, level: str) -> List[AntibodyEvidence]:
        if level not in EVIDENCE_LEVELS:
            raise ValueError(f"Invalid level: {level}")
        return [e for e in self._evidence.values() if e.evidence_level == level]

def self_test() -> bool:
    analyzer = AntibodyAnalyzer()
    analyzer.add(AntibodyEvidence("AB1", "VS_sars2", "Spike", "IgG", 0.95, "in_vitro"))
    analyzer.add(AntibodyEvidence("AB2", "VS_sars2", "Spike", "IgG", 0.85, "clinical_trial"))
    
    assert len(analyzer.by_virus("VS_sars2")) == 2
    assert len(analyzer.strongly_neutralizing("VS_sars2", 0.9)) == 1
    assert len(analyzer.by_evidence_level("clinical_trial")) == 1
    print("viral_antibody_evidence_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
