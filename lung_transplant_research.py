"""DESI Infinity System - Lung Transplant Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class LungCandidate:
    patient_id: str
    has_active_malignancy: bool
    age: int
    lung_allocation_score: float

class LungTransplantResearch:
    def evaluate_eligibility(self, candidate: LungCandidate) -> str:
        if candidate.age < 18 or candidate.age > 75:
            return "INELIGIBLE: Age outside standard transplant window."
        if candidate.has_active_malignancy:
            return "CONTRAINDICATION: Active extrapulmonary malignancy."
        if candidate.lung_allocation_score > 80.0:
            return "URGENT: High Lung Allocation Score (LAS). Priority listed."
            
        return "ELIGIBLE: Proceed with listing."

def self_test() -> bool:
    research = LungTransplantResearch()
    
    sick = LungCandidate("P1", False, 55, 85.0)
    assert "URGENT" in research.evaluate_eligibility(sick)
    
    cancer = LungCandidate("P2", True, 60, 50.0)
    assert "CONTRAINDICATION" in research.evaluate_eligibility(cancer)
    print("lung_transplant_research: OK")
    return True

if __name__ == "__main__":
    self_test()
