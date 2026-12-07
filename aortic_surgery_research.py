"""DESI Infinity System - Aortic Surgery Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class AorticPathology:
    segment: str # Ascending, Arch, Descending
    aneurysm_diameter_cm: float
    is_dissection: bool
    dissection_type: str = "none" # A or B

class AorticSurgeryResearch:
    def determine_urgency(self, path: AorticPathology) -> str:
        if path.aneurysm_diameter_cm < 0:
            raise ValueError("Diameter cannot be negative")
            
        # Type A dissection is a surgical emergency
        if path.is_dissection and path.dissection_type.upper() == "A":
            return "EMERGENCY: Type A dissection. Immediate open repair required."
            
        # Size thresholds for elective repair
        if path.segment == "Ascending" and path.aneurysm_diameter_cm >= 5.5:
            return "URGENT: Ascending aneurysm >= 5.5cm. Prophylactic repair indicated."
        if path.segment == "Descending" and path.aneurysm_diameter_cm >= 6.0:
            return "URGENT: Descending aneurysm >= 6.0cm. TEVAR evaluation."
            
        return "ROUTINE: Serial imaging and blood pressure control."

def self_test() -> bool:
    research = AorticSurgeryResearch()
    
    emergency = AorticPathology("Ascending", 4.5, True, "A")
    assert "EMERGENCY" in research.determine_urgency(emergency)
    
    elective = AorticPathology("Ascending", 5.6, False)
    assert "URGENT" in research.determine_urgency(elective)
    print("aortic_surgery_research: OK")
    return True

if __name__ == "__main__":
    self_test()
