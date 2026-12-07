"""DESI Infinity System - Cardiac Anatomy Database (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class CardiacStructure:
    structure_id: str
    name: str
    chamber: str # e.g., Left Ventricle, Right Atrium
    wall_thickness_mm: float
    is_conduction_system: bool = False

class CardiacAnatomyDB:
    def __init__(self) -> None:
        self._structures: Dict[str, CardiacStructure] = {}

    def add_structure(self, struct: CardiacStructure) -> None:
        if struct.wall_thickness_mm <= 0:
            raise ValueError("Wall thickness must be positive")
        self._structures[struct.structure_id] = struct

    def get_conduction_system(self) -> List[CardiacStructure]:
        """Nodes like SA and AV node. Crucial to avoid during surgery."""
        return [s for s in self._structures.values() if s.is_conduction_system]

    def get_thickest_wall(self) -> CardiacStructure:
        if not self._structures:
            raise ValueError("No structures in database")
        return max(self._structures.values(), key=lambda s: s.wall_thickness_mm)

def self_test() -> bool:
    db = CardiacAnatomyDB()
    db.add_structure(CardiacStructure("LV", "Left Ventricle", "LV", 12.0))
    db.add_structure(CardiacStructure("AVN", "AV Node", "Right Atrium", 1.0, True))
    
    assert len(db.get_conduction_system()) == 1
    assert db.get_conduction_system()[0].structure_id == "AVN"
    assert db.get_thickest_wall().structure_id == "LV"
    print("cardiac_anatomy_database: OK")
    return True

if __name__ == "__main__":
    self_test()
