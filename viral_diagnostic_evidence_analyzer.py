"""DESI Infinity System - Viral Diagnostic Evidence Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

ASSAY_TYPES = ("PCR", "Antigen", "Serology", "CRISPR", "Sequencing")

@dataclass
class DiagnosticEvidence:
    evidence_id: str
    virus_id: str
    assay_type: str
    target: str # e.g., N gene, Spike protein
    limit_of_detection: float
    is_clia_waived: bool = False

    def __post_init__(self) -> None:
        if not self.evidence_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.assay_type not in ASSAY_TYPES:
            raise ValueError(f"Invalid assay_type: {self.assay_type}")
        if self.limit_of_detection <= 0:
            raise ValueError("LOD must be > 0")

class DiagnosticAnalyzer:
    def __init__(self) -> None:
        self._evidence: Dict[str, DiagnosticEvidence] = {}

    def add(self, evidence: DiagnosticEvidence) -> None:
        if evidence.evidence_id in self._evidence:
            raise ValueError(f"duplicate evidence_id: {evidence.evidence_id}")
        self._evidence[evidence.evidence_id] = evidence

    def by_assay(self, assay_type: str) -> List[DiagnosticEvidence]:
        if assay_type not in ASSAY_TYPES:
            raise ValueError("Invalid assay")
        return [e for e in self._evidence.values() if e.assay_type == assay_type]

    def highly_sensitive(self, max_lod: float = 100.0) -> List[DiagnosticEvidence]:
        return [e for e in self._evidence.values() if e.limit_of_detection <= max_lod]

def self_test() -> bool:
    analyzer = DiagnosticAnalyzer()
    analyzer.add(DiagnosticEvidence("D1", "VS_sars2", "PCR", "N gene", 50.0))
    analyzer.add(DiagnosticEvidence("D2", "VS_sars2", "Antigen", "N protein", 500.0))
    
    assert len(analyzer.by_assay("PCR")) == 1
    assert len(analyzer.highly_sensitive(100.0)) == 1
    assert analyzer.highly_sensitive(100.0)[0].evidence_id == "D1"
    print("viral_diagnostic_evidence_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
