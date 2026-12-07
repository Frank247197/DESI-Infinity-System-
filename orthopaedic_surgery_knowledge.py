"""DESI Infinity System - Orthopaedic Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class OpenFracture:
    gustilo_grade: str # I, II, IIIA, IIIB, IIIC

    def determine_management(self) -> str:
        grade = self.gustilo_grade.upper()
        if grade == "I":
            return "PROTOCOL: IV antibiotics, irrigate, primary closure."
        if grade in ("IIIA", "IIIB"):
            return "PROTOCOL: IV antibiotics, extensive debridement, flap coverage."
        if grade == "IIIC":
            return "EMERGENCY: Arterial repair required immediately."
        return "PROTOCOL: Debridement and leave wound open (Grade II)."

def self_test() -> bool:
    assert "EMERGENCY" in OpenFracture("IIIC").determine_management()
    assert "primary closure" in OpenFracture("I").determine_management()
    print("orthopaedic_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
