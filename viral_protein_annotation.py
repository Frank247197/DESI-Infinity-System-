"""DESI Infinity System - Viral Protein Annotation (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ViralProtein:
    protein_id: str
    virus_id: str
    name: str
    gene_id: str
    modifications: List[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.protein_id or not self.virus_id:
            raise ValueError("protein_id and virus_id required")

class ProteinAnnotation:
    def __init__(self) -> None:
        self._proteins: Dict[str, ViralProtein] = {}

    def add(self, protein: ViralProtein) -> None:
        if protein.protein_id in self._proteins:
            raise ValueError(f"duplicate protein_id: {protein.protein_id}")
        self._proteins[protein.protein_id] = protein

    def get_by_gene(self, gene_id: str) -> List[ViralProtein]:
        return [p for p in self._proteins.values() if p.gene_id == gene_id]

    def with_modification(self, mod_type: str) -> List[ViralProtein]:
        return [p for p in self._proteins.values() if mod_type in p.modifications]

def self_test() -> bool:
    annot = ProteinAnnotation()
    annot.add(ViralProtein("P1", "VS_sars2", "Spike", "G2", ["glycosylation", "cleavage"]))
    annot.add(ViralProtein("P2", "VS_sars2", "Nucleocapsid", "G3", ["phosphorylation"]))
    
    assert len(annot.get_by_gene("G2")) == 1
    assert annot.with_modification("glycosylation")[0].name == "Spike"
    assert len(annot.with_modification("phosphorylation")) == 1
    print("viral_protein_annotation: OK")
    return True

if __name__ == "__main__":
    self_test()
