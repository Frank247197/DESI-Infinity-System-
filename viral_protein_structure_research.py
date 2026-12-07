"""DESI Infinity System - Viral Protein Structure Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class StructureRecord:
    pdb_id: str
    protein_id: str
    method: str # X-ray, Cryo-EM, NMR
    resolution_angstrom: float
    ligands: List[str]

    def __post_init__(self) -> None:
        if not self.pdb_id or not self.protein_id:
            raise ValueError("IDs required")
        if self.resolution_angstrom <= 0:
            raise ValueError("Resolution must be > 0")

class StructureResearch:
    def __init__(self) -> None:
        self._records: Dict[str, StructureRecord] = {}

    def add(self, record: StructureRecord) -> None:
        if record.pdb_id in self._records:
            raise ValueError(f"duplicate pdb_id: {record.pdb_id}")
        self._records[record.pdb_id] = record

    def get_by_protein(self, protein_id: str) -> List[StructureRecord]:
        return [r for r in self._records.values() if r.protein_id == protein_id]

    def high_resolution_structures(self, max_angstrom: float = 2.0) -> List[StructureRecord]:
        return [r for r in self._records.values() if r.resolution_angstrom <= max_angstrom]

def self_test() -> bool:
    research = StructureResearch()
    research.add(StructureRecord("6VXX", "P1", "Cryo-EM", 2.8, []))
    research.add(StructureRecord("6LZG", "P1", "X-ray", 1.8, ["ACE2"]))
    
    assert len(research.get_by_protein("P1")) == 2
    assert len(research.high_resolution_structures(2.0)) == 1
    assert research.high_resolution_structures(2.0)[0].pdb_id == "6LZG"
    print("viral_protein_structure_research: OK")
    return True

if __name__ == "__main__":
    self_test()
