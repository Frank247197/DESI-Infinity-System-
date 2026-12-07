"""DESI Infinity System - Viral Resistance Evidence Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ResistanceRecord:
    record_id: str
    virus_id: str
    drug_id: str
    mutation: str
    fold_reduction_efficacy: float

    def __post_init__(self) -> None:
        if not self.record_id or not self.virus_id or not self.drug_id:
            raise ValueError("IDs required")
        if self.fold_reduction_efficacy <= 0:
            raise ValueError("Fold reduction must be > 0")

class ResistanceAnalyzer:
    def __init__(self) -> None:
        self._records: Dict[str, ResistanceRecord] = {}

    def add(self, record: ResistanceRecord) -> None:
        if record.record_id in self._records:
            raise ValueError(f"duplicate record_id: {record.record_id}")
        self._records[record.record_id] = record

    def by_drug(self, drug_id: str) -> List[ResistanceRecord]:
        return [r for r in self._records.values() if r.drug_id == drug_id]

    def high_level_resistance(self, min_fold: float = 10.0) -> List[ResistanceRecord]:
        return [r for r in self._records.values() if r.fold_reduction_efficacy >= min_fold]

def self_test() -> bool:
    analyzer = ResistanceAnalyzer()
    analyzer.add(ResistanceRecord("R1", "VS_sars2", "Paxlovid", "E166V", 15.0))
    analyzer.add(ResistanceRecord("R2", "VS_sars2", "Remdesivir", "V792I", 5.0))
    
    assert len(analyzer.by_drug("Paxlovid")) == 1
    assert len(analyzer.high_level_resistance(10.0)) == 1
    assert analyzer.high_level_resistance(10.0)[0].mutation == "E166V"
    print("viral_resistance_evidence_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
