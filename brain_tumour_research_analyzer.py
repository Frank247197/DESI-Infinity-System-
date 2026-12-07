"""DESI Infinity System - Brain Tumour Research Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class BrainTumour:
    tumour_id: str
    name: str
    who_grade: int # 1 to 4
    is_metastatic: bool
    molecular_markers: List[str]

class BrainTumourAnalyzer:
    def __init__(self) -> None:
        self._tumours: Dict[str, BrainTumour] = {}

    def add_tumour(self, tumour: BrainTumour) -> None:
        if not (1 <= tumour.who_grade <= 4):
            raise ValueError("WHO grade must be 1-4")
        self._tumours[tumour.tumour_id] = tumour

    def get_high_grade(self) -> List[BrainTumour]:
        """Grade 3 and 4 tumours are highly aggressive."""
        return [t for t in self._tumours.values() if t.who_grade >= 3]

    def get_by_marker(self, marker: str) -> List[BrainTumour]:
        return [t for t in self._tumours.values() if marker in t.molecular_markers]

def self_test() -> bool:
    analyzer = BrainTumourAnalyzer()
    analyzer.add_tumour(BrainTumour("T1", "Glioblastoma", 4, False, ["IDH-wildtype", "MGMT-unmethylated"]))
    analyzer.add_tumour(BrainTumour("T2", "Meningioma", 1, False, []))
    analyzer.add_tumour(BrainTumour("T3", "Metastatic Lung Adenocarcinoma", 4, True, ["EGFR"]))
    
    assert len(analyzer.get_high_grade()) == 2
    assert len(analyzer.get_by_marker("EGFR")) == 1
    print("brain_tumour_research_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
