"""DESI Infinity System - Neurosurgery Knowledge Database (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class NeurosurgicalProcedure:
    procedure_id: str
    name: str
    approach: str # e.g., pterional, retrosigmoid
    typical_duration_min: int
    requires_craniotomy: bool

class NeurosurgeryDB:
    def __init__(self) -> None:
        self._procedures: Dict[str, NeurosurgicalProcedure] = {}

    def add(self, procedure: NeurosurgicalProcedure) -> None:
        if procedure.procedure_id in self._procedures:
            raise ValueError(f"duplicate procedure_id: {procedure.procedure_id}")
        self._procedures[procedure.procedure_id] = procedure

    def get_by_approach(self, approach: str) -> List[NeurosurgicalProcedure]:
        return [p for p in self._procedures.values() if p.approach.lower() == approach.lower()]

    def get_long_procedures(self, min_duration: int = 240) -> List[NeurosurgicalProcedure]:
        return [p for p in self._procedures.values() if p.typical_duration_min >= min_duration]

def self_test() -> bool:
    db = NeurosurgeryDB()
    db.add(NeurosurgicalProcedure("N1", "Clipping of MCA aneurysm", "Pterional", 180, True))
    db.add(NeurosurgicalProcedure("N2", "Resection of Vestibular Schwannoma", "Retrosigmoid", 300, True))
    db.add(NeurosurgicalProcedure("N3", "Lumbar microdiscectomy", "Posterior", 60, False))
    
    assert len(db.get_by_approach("Pterional")) == 1
    assert len(db.get_long_procedures(240)) == 1
    assert db.get_long_procedures(240)[0].name == "Resection of Vestibular Schwannoma"
    print("neurosurgery_knowledge_database: OK")
    return True

if __name__ == "__main__":
    self_test()
