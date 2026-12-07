"""DESI Infinity System - Viral Imaging Research Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

MODALITIES = ("CT", "MRI", "X-ray", "Ultrasound", "PET")

@dataclass
class ImagingFinding:
    finding_id: str
    virus_id: str
    modality: str
    feature: str # e.g., Ground-glass opacity
    sensitivity: float
    specificity: float

    def __post_init__(self) -> None:
        if not self.finding_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.modality not in MODALITIES:
            raise ValueError(f"Invalid modality: {self.modality}")
        if not (0.0 <= self.sensitivity <= 1.0 and 0.0 <= self.specificity <= 1.0):
            raise ValueError("Metrics must be 0-1")

class ImagingAnalyzer:
    def __init__(self) -> None:
        self._findings: Dict[str, ImagingFinding] = {}

    def add(self, finding: ImagingFinding) -> None:
        if finding.finding_id in self._findings:
            raise ValueError(f"duplicate finding_id: {finding.finding_id}")
        self._findings[finding.finding_id] = finding

    def by_modality(self, modality: str) -> List[ImagingFinding]:
        if modality not in MODALITIES:
            raise ValueError("Invalid modality")
        return [f for f in self._findings.values() if f.modality == modality]

    def highly_accurate(self, min_acc: float = 0.8) -> List[ImagingFinding]:
        return [f for f in self._findings.values() if (f.sensitivity + f.specificity) / 2 >= min_acc]

def self_test() -> bool:
    analyzer = ImagingAnalyzer()
    analyzer.add(ImagingFinding("F1", "VS_sars2", "CT", "Ground-glass opacity", 0.85, 0.90))
    analyzer.add(ImagingFinding("F2", "VS_sars2", "X-ray", "Consolidation", 0.60, 0.70))
    
    assert len(analyzer.by_modality("CT")) == 1
    assert len(analyzer.highly_accurate(0.8)) == 1
    assert analyzer.highly_accurate(0.8)[0].feature == "Ground-glass opacity"
    print("viral_imaging_research_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
