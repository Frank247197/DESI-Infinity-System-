"""DESI Infinity System - Brain Tumour Surgical Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ResectionPlan:
    tumour_id: str
    tumour_volume_cc: float
    eloquent_cortex_involved: bool
    planned_resection_percent: float

class TumourSurgicalResearch:
    def validate_resection_plan(self, plan: ResectionPlan) -> str:
        if not (0.0 <= plan.planned_resection_percent <= 100.0):
            raise ValueError("Resection percent must be 0-100")
            
        if plan.eloquent_cortex_involved and plan.planned_resection_percent > 80.0:
            return "WARNING: High risk of neurological deficit. Consider awake craniotomy with mapping."
            
        if plan.planned_resection_percent >= 95.0:
            return "APPROVED: Gross total resection planned."
            
        return "APPROVED: Subtotal resection planned for safety."

def self_test() -> bool:
    research = TumourSurgicalResearch()
    
    # Safe plan
    p1 = ResectionPlan("T1", 20.0, False, 100.0)
    assert "APPROVED" in research.validate_resection_plan(p1)
    
    # Dangerous plan (too aggressive near speech center)
    p2 = ResectionPlan("T2", 15.0, True, 95.0)
    assert "WARNING" in research.validate_resection_plan(p2)
    print("brain_tumour_surgical_research: OK")
    return True

if __name__ == "__main__":
    self_test()
