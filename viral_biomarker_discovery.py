"""DESI Infinity System - Viral Biomarker Discovery (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ViralBiomarker:
    biomarker_id: str
    virus_id: str
    name: str
    sample_type: str # e.g., blood, saliva, CSF
    sensitivity: float
    specificity: float

    def __post_init__(self) -> None:
        if not self.biomarker_id or not self.virus_id:
            raise ValueError("IDs required")
        for val in (self.sensitivity, self.specificity):
            if not (0.0 <= val <= 1.0):
                raise ValueError("Metrics must be 0-1")

class BiomarkerDiscovery:
    def __init__(self) -> None:
        self._markers: Dict[str, ViralBiomarker] = {}

    def add(self, marker: ViralBiomarker) -> None:
        if marker.biomarker_id in self._markers:
            raise ValueError(f"duplicate biomarker_id: {marker.biomarker_id}")
        self._markers[marker.biomarker_id] = marker

    def high_performance(self, min_sens: float = 0.9, min_spec: float = 0.9) -> List[ViralBiomarker]:
        return [m for m in self._markers.values() if m.sensitivity >= min_sens and m.specificity >= min_spec]

    def by_sample_type(self, sample_type: str) -> List[ViralBiomarker]:
        return [m for m in self._markers.values() if m.sample_type == sample_type]

def self_test() -> bool:
    discovery = BiomarkerDiscovery()
    discovery.add(ViralBiomarker("B1", "VS_sars2", "Spike antigen", "nasal", 0.95, 0.98))
    discovery.add(ViralBiomarker("B2", "VS_sars2", "RNA", "blood", 0.85, 0.99))
    
    assert len(discovery.high_performance()) == 1
    assert len(discovery.by_sample_type("blood")) == 1
    assert discovery.high_performance()[0].biomarker_id == "B1"
    print("viral_biomarker_discovery: OK")
    return True

if __name__ == "__main__":
    self_test()
