"""DESI Infinity System - Surgical Anatomy Knowledge Base (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class AnatomicalStructure:
    structure_id: str
    name: str
    system: str # e.g., nervous, cardiovascular
    parent_structure_id: str = ""
    critical_nerves: List[str] = field(default_factory=list) # Nerves to avoid

    def __post_init__(self) -> None:
        if not self.structure_id or not self.name:
            raise ValueError("ID and name required")

class AnatomyKnowledgeBase:
    def __init__(self) -> None:
        self._structures: Dict[str, AnatomicalStructure] = {}

    def add_structure(self, structure: AnatomicalStructure) -> None:
        if structure.structure_id in self._structures:
            raise ValueError(f"duplicate structure_id: {structure.structure_id}")
        self._structures[structure.structure_id] = structure

    def get_children(self, parent_id: str) -> List[AnatomicalStructure]:
        return [s for s in self._structures.values() if s.parent_structure_id == parent_id]

    def get_critical_nerves(self, structure_id: str) -> List[str]:
        if structure_id not in self._structures:
            raise ValueError("Structure not found")
        return self._structures[structure_id].critical_nerves

def self_test() -> bool:
    anatomy = AnatomyKnowledgeBase()
    anatomy.add_structure(AnatomicalStructure("A1", "Brain", "Nervous"))
    anatomy.add_structure(AnatomicalStructure("A2", "Frontal Lobe", "Nervous", "A1", ["Olfactory Nerve"]))
    anatomy.add_structure(AnatomicalStructure("A3", "Parietal Lobe", "Nervous", "A1"))
    
    assert len(anatomy.get_children("A1")) == 2
    assert "Olfactory Nerve" in anatomy.get_critical_nerves("A2")
    print("surgical_anatomy_knowledge_base: OK")
    return True

if __name__ == "__main__":
    self_test()
