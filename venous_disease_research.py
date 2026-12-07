"""DESI Infinity System - Venous Disease Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class CEAPClass:
    c_class: int # 0 to 6
    has_dvt_history: bool

class VenousDiseaseResearch:
    def evaluate_severity(self, ceap: CEAPClass) -> str:
        """CEAP classification (Clinical, Etiology, Anatomy, Pathophysiology)."""
        if not (0 <= ceap.c_class <= 6):
            raise ValueError("CEAP class must be 0-6")
            
        if ceap.has_dvt_history:
            return "POST-THROMBOTIC SYNDROME: High risk of recurrence. Anticoagulation review."
            
        if ceap.c_class == 0:
            return "NORMAL: No visible venous disease."
        elif ceap.c_class <= 2:
            return "MILD: Varicose veins/teleangiectasia. Conservative management."
        elif ceap.c_class <= 4:
            return "MODERATE: Edema/skin changes. Consider venous ablation or stripping."
        else:
            return "SEVERE: Healed (C5) or Active (C6) venous ulcer. Urgent compression therapy."

def self_test() -> bool:
    research = VenousDiseaseResearch()
    
    mild = CEAPClass(2, False)
    assert "MILD" in research.evaluate_severity(mild)
    
    ulcer = CEAPClass(6, False)
    assert "SEVERE" in research.evaluate_severity(ulcer)
    
    dvt = CEAPClass(3, True)
    assert "POST-THROMBOTIC" in research.evaluate_severity(dvt)
    print("venous_disease_research: OK")
    return True

if __name__ == "__main__":
    self_test()
