"""DESI Infinity System - Surgical Clinical Criteria Engine (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ClinicalGuideline:
    procedure: str
    max_bmi: float
    requires_cardiac_clearance: bool

    def check_patient(self, bmi: float, has_cardiac_clearance: bool) -> str:
        if bmi > self.max_bmi:
            return f"CONTRAINDICATED: BMI {bmi} exceeds max {self.max_bmi} for {self.procedure}."
        if self.requires_cardiac_clearance and not has_cardiac_clearance:
            return "ON HOLD: Cardiology clearance required."
        return "APPROVED: Patient meets clinical criteria."

def self_test() -> bool:
    guideline = ClinicalGuideline("Bariatric Surgery", max_bmi=50.0, requires_cardiac_clearance=True)
    assert "CONTRAINDICATED" in guideline.check_patient(55.0, True)
    assert "ON HOLD" in guideline.check_patient(45.0, False)
    assert "APPROVED" in guideline.check_patient(45.0, True)
    print("surgical_clinical_criteria_engine: OK")
    return True

if __name__ == "__main__": self_test()
