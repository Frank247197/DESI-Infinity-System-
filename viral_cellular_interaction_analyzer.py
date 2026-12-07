"""DESI Infinity System - Viral Cellular Interaction Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

EFFECTS = ("inhibit", "activate", "degrade", "mimic", "unknown")

@dataclass
class CellularInteraction:
    interaction_id: str
    virus_id: str
    viral_protein: str
    host_pathway: str
    effect: str

    def __post_init__(self) -> None:
        if not self.interaction_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.effect not in EFFECTS:
            raise ValueError(f"Invalid effect: {self.effect}")

class CellularInteractionAnalyzer:
    def __init__(self) -> None:
        self._interactions: Dict[str, CellularInteraction] = {}

    def add(self, interaction: CellularInteraction) -> None:
        if interaction.interaction_id in self._interactions:
            raise ValueError(f"duplicate interaction_id: {interaction.interaction_id}")
        self._interactions[interaction.interaction_id] = interaction

    def by_virus(self, virus_id: str) -> List[CellularInteraction]:
        return [i for i in self._interactions.values() if i.virus_id == virus_id]

    def by_pathway(self, pathway: str) -> List[CellularInteraction]:
        return [i for i in self._interactions.values() if i.host_pathway == pathway]

    def by_effect(self, virus_id: str, effect: str) -> List[CellularInteraction]:
        if effect not in EFFECTS:
            raise ValueError("Invalid effect")
        return [i for i in self.by_virus(virus_id) if i.effect == effect]

def self_test() -> bool:
    analyzer = CellularInteractionAnalyzer()
    analyzer.add(CellularInteraction("CI1", "VS_sars2", "Nsp1", "interferon_signaling", "inhibit"))
    analyzer.add(CellularInteraction("CI2", "VS_sars2", "ORF3a", "inflammasome", "activate"))
    analyzer.add(CellularInteraction("CI3", "VS_hiv1", "Vpu", "CD4_trafficking", "degrade"))
    
    assert len(analyzer.by_virus("VS_sars2")) == 2
    assert len(analyzer.by_pathway("inflammasome")) == 1
    assert len(analyzer.by_effect("VS_sars2", "inhibit")) == 1
    print("viral_cellular_interaction_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
