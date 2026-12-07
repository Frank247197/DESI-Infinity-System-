"""DESI Infinity System - Viral Antiviral Research Registry (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

MECHANISMS = ("polymerase_inhibitor", "protease_inhibitor", "entry_inhibitor", "immunomodulator")

@dataclass
class AntiviralRecord:
    drug_id: str
    virus_id: str
    name: str
    mechanism: str
    target_protein: str
    approved_status: bool = False

    def __post_init__(self) -> None:
        if not self.drug_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.mechanism not in MECHANISMS:
            raise ValueError(f"Invalid mechanism: {self.mechanism}")

class AntiviralRegistry:
    def __init__(self) -> None:
        self._drugs: Dict[str, AntiviralRecord] = {}

    def add(self, record: AntiviralRecord) -> None:
        if record.drug_id in self._drugs:
            raise ValueError(f"duplicate drug_id: {record.drug_id}")
        self._drugs[record.drug_id] = record

    def by_virus(self, virus_id: str) -> List[AntiviralRecord]:
        return [d for d in self._drugs.values() if d.virus_id == virus_id]

    def by_mechanism(self, virus_id: str, mechanism: str) -> List[AntiviralRecord]:
        if mechanism not in MECHANISMS:
            raise ValueError("Invalid mechanism")
        return [d for d in self.by_virus(virus_id) if d.mechanism == mechanism]

    def approved_drugs(self) -> List[AntiviralRecord]:
        return [d for d in self._drugs.values() if d.approved_status]

def self_test() -> bool:
    reg = AntiviralRegistry()
    reg.add(AntiviralRecord("A1", "VS_sars2", "Paxlovid", "protease_inhibitor", "Mpro", True))
    reg.add(AntiviralRecord("A2", "VS_sars2", "Remdesivir", "polymerase_inhibitor", "RdRp", True))
    
    assert len(reg.by_virus("VS_sars2")) == 2
    assert len(reg.by_mechanism("VS_sars2", "protease_inhibitor")) == 1
    assert len(reg.approved_drugs()) == 2
    print("viral_antiviral_research_registry: OK")
    return True

if __name__ == "__main__":
    self_test()
