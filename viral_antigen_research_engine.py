"""DESI Infinity System - Viral Antigen Research Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class AntigenRecord:
    antigen_id: str
    virus_id: str
    protein_name: str
    epitope_sequence: str
    immunogenicity_score: float # 0.0 to 1.0

    def __post_init__(self) -> None:
        if not self.antigen_id or not self.virus_id:
            raise ValueError("antigen_id and virus_id required")
        if not (0.0 <= self.immunogenicity_score <= 1.0):
            raise ValueError("immunogenicity_score must be between 0 and 1")

class AntigenResearchEngine:
    def __init__(self) -> None:
        self._antigens: Dict[str, AntigenRecord] = {}

    def add(self, antigen: AntigenRecord) -> None:
        if antigen.antigen_id in self._antigens:
            raise ValueError(f"duplicate antigen_id: {antigen.antigen_id}")
        self._antigens[antigen.antigen_id] = antigen

    def get_by_virus(self, virus_id: str) -> List[AntigenRecord]:
        return [a for a in self._antigens.values() if a.virus_id == virus_id]

    def highly_immunogenic(self, virus_id: str, threshold: float = 0.8) -> List[AntigenRecord]:
        return [a for a in self.get_by_virus(virus_id) if a.immunogenicity_score >= threshold]

def self_test() -> bool:
    engine = AntigenResearchEngine()
    engine.add(AntigenRecord("AG1", "VS_sars2", "Spike", "NITNLCPFGEVFNATR", 0.95))
    engine.add(AntigenRecord("AG2", "VS_sars2", "Nucleocapsid", "MSDNGPQSNQ", 0.75))
    
    assert len(engine.get_by_virus("VS_sars2")) == 2
    assert len(engine.highly_immunogenic("VS_sars2", 0.8)) == 1
    assert engine.highly_immunogenic("VS_sars2", 0.8)[0].antigen_id == "AG1"
    print("viral_antigen_research_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
