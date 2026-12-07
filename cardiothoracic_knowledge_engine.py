"""DESI Infinity System - Cardiothoracic Knowledge Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class CardioProcedure:
    procedure_id: str
    name: str
    requires_bypass: bool
    expected_blood_loss_ml: int

class CardioKnowledgeEngine:
    def __init__(self) -> None:
        self._procedures: Dict[str, CardioProcedure] = {}

    def add_procedure(self, proc: CardioProcedure) -> None:
        if proc.expected_blood_loss_ml < 0:
            raise ValueError("Blood loss cannot be negative")
        self._procedures[proc.procedure_id] = proc

    def get_bypass_procedures(self) -> List[CardioProcedure]:
        return [p for p in self._procedures.values() if p.requires_bypass]

    def high_blood_loss_risk(self, min_ml: int = 500) -> List[CardioProcedure]:
        return [p for p in self._procedures.values() if p.expected_blood_loss_ml >= min_ml]

def self_test() -> bool:
    engine = CardioKnowledgeEngine()
    engine.add_procedure(CardioProcedure("CABG", "Coronary Artery Bypass Graft", True, 600))
    engine.add_procedure(CardioProcedure("VATS", "Video-Assisted Thoracoscopic Surgery", False, 150))
    
    assert len(engine.get_bypass_procedures()) == 1
    assert engine.get_bypass_procedures()[0].procedure_id == "CABG"
    assert len(engine.high_blood_loss_risk(500)) == 1
    print("cardiothoracic_knowledge_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
