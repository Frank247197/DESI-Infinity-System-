"""DESI Infinity System - Cerebrovascular Surgery Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class BypassProcedure:
    procedure_id: str
    donor_vessel: str
    recipient_vessel: str
    expected_flow_ml_min: float
    ischemia_time_min: float

class CerebrovascularResearch:
    def __init__(self, max_ischemia_time: float = 20.0) -> None:
        self.max_ischemia = max_ischemia_time
        self._procedures: dict[str, BypassProcedure] = {}

    def add_procedure(self, proc: BypassProcedure) -> None:
        if proc.expected_flow_ml_min <= 0:
            raise ValueError("Flow must be positive")
        self._procedures[proc.procedure_id] = proc

    def is_safe_to_proceed(self, procedure_id: str) -> bool:
        """Checks if the planned temporary occlusion is safe for the brain."""
        if procedure_id not in self._procedures:
            raise ValueError("Procedure not found")
            
        proc = self._procedures[procedure_id]
        if proc.ischemia_time_min > self.max_ischemia:
            raise RuntimeError(f"HAZARD: Ischemia time {proc.ischemia_time_min}m exceeds safe limit of {self.max_ischemia}m")
        return True

def self_test() -> bool:
    research = CerebrovascularResearch()
    research.add_procedure(BypassProcedure("B1", "STA", "MCA", 45.0, 15.0))
    research.add_procedure(BypassProcedure("B2", "STA", "ACA", 30.0, 25.0))
    
    assert research.is_safe_to_proceed("B1") is True
    
    try:
        research.is_safe_to_proceed("B2") # Ischemia 25m > 20m limit
        raise AssertionError("Expected ischemia hazard")
    except RuntimeError:
        pass
    print("cerebrovascular_surgery_research: OK")
    return True

if __name__ == "__main__":
    self_test()
