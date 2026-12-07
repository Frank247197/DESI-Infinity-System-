"""DESI Infinity System - Viral Immune Evasion Literature (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

EVASION_TACTICS = ("mhc_downregulation", "interferon_antagonism", "complement_inhibition", "antibody_escape", "apoptosis_inhibition")

@dataclass
class EvasionPaper:
    paper_id: str
    virus_id: str
    tactic: str
    protein_involved: str
    year: int

    def __post_init__(self) -> None:
        if not self.paper_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.tactic not in EVASION_TACTICS:
            raise ValueError(f"Invalid tactic: {self.tactic}")
        if self.year < 1900 or self.year > 2100:
            raise ValueError("Invalid year")

class EvasionLiterature:
    def __init__(self) -> None:
        self._papers: Dict[str, EvasionPaper] = {}

    def add(self, paper: EvasionPaper) -> None:
        if paper.paper_id in self._papers:
            raise ValueError(f"duplicate paper_id: {paper.paper_id}")
        self._papers[paper.paper_id] = paper

    def by_tactic(self, virus_id: str, tactic: str) -> List[EvasionPaper]:
        if tactic not in EVASION_TACTICS:
            raise ValueError("Invalid tactic")
        return [p for p in self._papers.values() if p.virus_id == virus_id and p.tactic == tactic]

    def recent_publications(self, year_min: int) -> List[EvasionPaper]:
        return [p for p in self._papers.values() if p.year >= year_min]

def self_test() -> bool:
    lit = EvasionLiterature()
    lit.add(EvasionPaper("P1", "VS_sars2", "interferon_antagonism", "Nsp1", 2020))
    lit.add(EvasionPaper("P2", "VS_sars2", "mhc_downregulation", "ORF8", 2021))
    
    assert len(lit.by_tactic("VS_sars2", "interferon_antagonism")) == 1
    assert len(lit.recent_publications(2021)) == 1
    assert lit.recent_publications(2021)[0].paper_id == "P2"
    print("viral_immune_evasion_literature: OK")
    return True

if __name__ == "__main__":
    self_test()
