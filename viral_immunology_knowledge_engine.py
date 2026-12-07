"""DESI Infinity System - Viral Immunology Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

PATHWAY_TYPES = ("interferon", "inflammasome", "nfkb", "antigen_presentation", "complement")

@dataclass
class ImmunologyFact:
    fact_id: str
    virus_id: str
    pathway: str
    mechanism: str
    is_evasion: bool = False

    def __post_init__(self) -> None:
        if not self.fact_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.pathway not in PATHWAY_TYPES:
            raise ValueError(f"Invalid pathway: {self.pathway}")

class ImmunologyKnowledgeEngine:
    def __init__(self) -> None:
        self._facts: Dict[str, ImmunologyFact] = {}

    def add(self, fact: ImmunologyFact) -> None:
        if fact.fact_id in self._facts:
            raise ValueError(f"duplicate fact_id: {fact.fact_id}")
        self._facts[fact.fact_id] = fact

    def by_pathway(self, virus_id: str, pathway: str) -> List[ImmunologyFact]:
        if pathway not in PATHWAY_TYPES:
            raise ValueError("Invalid pathway")
        return [f for f in self._facts.values() if f.virus_id == virus_id and f.pathway == pathway]

    def evasion_mechanisms(self, virus_id: str) -> List[ImmunologyFact]:
        return [f for f in self._facts.values() if f.virus_id == virus_id and f.is_evasion]

def self_test() -> bool:
    engine = ImmunologyKnowledgeEngine()
    engine.add(ImmunologyFact("F1", "VS_sars2", "interferon", "Nsp1 blocks translation of IFN", True))
    engine.add(ImmunologyFact("F2", "VS_sars2", "inflammasome", "NLRP3 activation", False))
    
    assert len(engine.by_pathway("VS_sars2", "interferon")) == 1
    assert len(engine.evasion_mechanisms("VS_sars2")) == 1
    assert engine.evasion_mechanisms("VS_sars2")[0].fact_id == "F1"
    print("viral_immunology_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
