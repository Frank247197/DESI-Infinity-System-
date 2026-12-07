"""DESI Infinity System - Viral Vaccine Research Registry (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

PLATFORMS = ("mRNA", "viral_vector", "protein_subunit", "inactivated", "live_attenuated")

@dataclass
class VaccineRecord:
    vaccine_id: str
    virus_id: str
    name: str
    platform: str
    target_antigen: str
    efficacy_pct: float

    def __post_init__(self) -> None:
        if not self.vaccine_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.platform not in PLATFORMS:
            raise ValueError(f"Invalid platform: {self.platform}")
        if not (0.0 <= self.efficacy_pct <= 100.0):
            raise ValueError("Efficacy must be 0-100")

class VaccineRegistry:
    def __init__(self) -> None:
        self._vaccines: Dict[str, VaccineRecord] = {}

    def add(self, record: VaccineRecord) -> None:
        if record.vaccine_id in self._vaccines:
            raise ValueError(f"duplicate vaccine_id: {record.vaccine_id}")
        self._vaccines[record.vaccine_id] = record

    def by_virus(self, virus_id: str) -> List[VaccineRecord]:
        return [v for v in self._vaccines.values() if v.virus_id == virus_id]

    def highly_efficacious(self, virus_id: str, threshold: float = 80.0) -> List[VaccineRecord]:
        return [v for v in self.by_virus(virus_id) if v.efficacy_pct >= threshold]

def self_test() -> bool:
    reg = VaccineRegistry()
    reg.add(VaccineRecord("V1", "VS_sars2", "Comirnaty", "mRNA", "Spike", 95.0))
    reg.add(VaccineRecord("V2", "VS_sars2", "CoronaVac", "inactivated", "Whole virus", 65.0))
    
    assert len(reg.by_virus("VS_sars2")) == 2
    assert len(reg.highly_efficacious("VS_sars2", 80.0)) == 1
    print("viral_vaccine_research_registry: OK")
    return True

if __name__ == "__main__":
    self_test()
