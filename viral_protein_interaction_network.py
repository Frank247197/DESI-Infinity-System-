"""DESI Infinity System - Viral Protein Interaction Network (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List, Set

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ViralInteraction:
    source_protein: str
    target_protein: str
    evidence: str = "yeast_two_hybrid"

class ProteinInteractionNetwork:
    def __init__(self) -> None:
        self._edges: List[ViralInteraction] = []
        self._adjacency: Dict[str, Set[str]] = {}

    def add(self, edge: ViralInteraction) -> None:
        if edge.source_protein == edge.target_protein:
            raise ValueError("Self-interactions not allowed")
        self._edges.append(edge)
        self._adjacency.setdefault(edge.source_protein, set()).add(edge.target_protein)
        self._adjacency.setdefault(edge.target_protein, set()).add(edge.source_protein)

    def get_neighbors(self, protein_id: str) -> List[str]:
        return list(self._adjacency.get(protein_id, []))

    def degree(self, protein_id: str) -> int:
        return len(self._adjacency.get(protein_id, []))

    def hub_proteins(self, min_degree: int = 2) -> List[str]:
        return [p for p, nbrs in self._adjacency.items() if len(nbrs) >= min_degree]

def self_test() -> bool:
    net = ProteinInteractionNetwork()
    net.add(ViralInteraction("Nsp1", "Nsp2"))
    net.add(ViralInteraction("Nsp2", "Nsp3"))
    net.add(ViralInteraction("Nsp1", "Nsp3"))
    net.add(ViralInteraction("Spike", "Nsp1"))
    
    assert len(net.get_neighbors("Nsp1")) == 3
    assert net.degree("Nsp1") == 3
    assert net.degree("Spike") == 1
    assert "Nsp1" in net.hub_proteins(2) and "Nsp2" in net.hub_proteins(2)
    print("viral_protein_interaction_network: OK")
    return True

if __name__ == "__main__":
    self_test()
