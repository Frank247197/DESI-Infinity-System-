"""DESI Infinity System - Vascular Surgery Knowledge (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class VascularPathology:
    pathology_id: str
    name: str
    vessel_type: str # Artery, Vein
    is_life_threatening: bool

class VascularSurgeryKnowledge:
    def __init__(self) -> None:
        self._pathologies: Dict[str, VascularPathology] = {}

    def add_pathology(self, pathology: VascularPathology) -> None:
        self._pathologies[pathology.pathology_id] = pathology

    def get_emergencies(self) -> List[VascularPathology]:
        """Conditions like ruptured AAA or acute limb ischemia."""
        return [p for p in self._pathologies.values() if p.is_life_threatening]

    def get_by_vessel_type(self, vessel_type: str) -> List[VascularPathology]:
        return [p for p in self._pathologies.values() if p.vessel_type.lower() == vessel_type.lower()]

def self_test() -> bool:
    knowledge = VascularSurgeryKnowledge()
    knowledge.add_pathology(VascularPathology("V1", "Ruptured AAA", "Artery", True))
    knowledge.add_pathology(VascularPathology("V2", "Varicose Veins", "Vein", False))
    
    assert len(knowledge.get_emergencies()) == 1
    assert knowledge.get_emergencies()[0].pathology_id == "V1"
    assert len(knowledge.get_by_vessel_type("Vein")) == 1
    print("vascular_surgery_knowledge: OK")
    return True

if __name__ == "__main__":
    self_test()
