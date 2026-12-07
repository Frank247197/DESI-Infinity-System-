"""DESI Infinity System - Viral Protein Host Interactions (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

EVIDENCE_TYPES = ("experimental", "predicted", "literature")

@dataclass
class HostInteraction:
    viral_protein_id: str
    host_protein_symbol: str
    interaction_type: str # e.g., binding, cleavage
    evidence: str

    def __post_init__(self) -> None:
        if not self.viral_protein_id or not self.host_protein_symbol:
            raise ValueError("IDs required")
        if self.evidence not in EVIDENCE_TYPES:
            raise ValueError(f"Invalid evidence: {self.evidence}")

class HostInteractionEngine:
    def __init__(self) -> None:
        self._interactions: List[HostInteraction] = []

    def add(self, interaction: HostInteraction) -> None:
        self._interactions.append(interaction)

    def get_host_targets(self, viral_protein_id: str) -> List[str]:
        return list({i.host_protein_symbol for i in self._interactions if i.viral_protein_id == viral_protein_id})

    def get_viral_proteins_targeting(self, host_protein: str) -> List[str]:
        return list({i.viral_protein_id for i in self._interactions if i.host_protein_symbol == host_protein})

    def experimental_interactions(self) -> List[HostInteraction]:
        return [i for i in self._interactions if i.evidence == "experimental"]

def self_test() -> bool:
    engine = HostInteractionEngine()
    engine.add(HostInteraction("Spike", "ACE2", "binding", "experimental"))
    engine.add(HostInteraction("Spike", "TMPRSS2", "cleavage", "experimental"))
    engine.add(HostInteraction("Nsp1", "RPS3", "binding", "predicted"))
    
    assert len(engine.get_host_targets("Spike")) == 2
    assert engine.get_viral_proteins_targeting("ACE2") == ["Spike"]
    assert len(engine.experimental_interactions()) == 2
    print("viral_protein_host_interactions: OK")
    return True

if __name__ == "__main__":
    self_test()
