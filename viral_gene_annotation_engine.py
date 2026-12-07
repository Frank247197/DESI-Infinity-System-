"""DESI Infinity System - Viral Gene Annotation Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ViralGene:
    gene_id: str
    virus_id: str
    name: str
    start: int
    end: int
    function: str = "unknown"

    def __post_init__(self) -> None:
        if not self.gene_id or not self.virus_id or not self.name:
            raise ValueError("gene_id, virus_id, and name required")
        if self.start < 0 or self.end <= self.start:
            raise ValueError("Invalid coordinates: start must be >= 0 and < end")

class GeneAnnotationEngine:
    def __init__(self) -> None:
        self._genes: Dict[str, ViralGene] = {}
        self._virus_index: Dict[str, List[str]] = {}

    def add(self, gene: ViralGene) -> None:
        if gene.gene_id in self._genes:
            raise ValueError(f"duplicate gene_id: {gene.gene_id}")
        self._genes[gene.gene_id] = gene
        self._virus_index.setdefault(gene.virus_id, []).append(gene.gene_id)

    def get_for_virus(self, virus_id: str) -> List[ViralGene]:
        return [self._genes[gid] for gid in self._virus_index.get(virus_id, [])]

    def find_gene_at_position(self, virus_id: str, pos: int) -> List[ViralGene]:
        return [g for g in self.get_for_virus(virus_id) if g.start <= pos < g.end]

def self_test() -> bool:
    engine = GeneAnnotationEngine()
    engine.add(ViralGene("G1", "VS_sars2", "ORF1a", 0, 13000, "polyprotein"))
    engine.add(ViralGene("G2", "VS_sars2", "S", 21563, 25384, "spike"))
    
    assert len(engine.get_for_virus("VS_sars2")) == 2
    assert engine.find_gene_at_position("VS_sars2", 22000)[0].name == "S"
    assert len(engine.find_gene_at_position("VS_sars2", 20000)) == 0
    print("viral_gene_annotation_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
