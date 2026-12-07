"""DESI Infinity System - Bariatric Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BariatricPatient:
    bmi: float
    has_type_2_diabetes: bool
    has_severe_psychiatric_illness: bool

    def evaluate_eligibility(self) -> str:
        if self.has_severe_psychiatric_illness:
            return "CONTRAINDICATED: Uncontrolled psychiatric illness."
        if self.bmi >= 40.0:
            return "ELIGIBLE: BMI >= 40."
        if self.bmi >= 35.0 and self.has_type_2_diabetes:
            return "ELIGIBLE: BMI >= 35 with T2DM comorbidity."
        return "INELIGIBLE: Does not meet NIH criteria."

def self_test() -> bool:
    assert "ELIGIBLE" in BariatricPatient(36.0, True, False).evaluate_eligibility()
    assert "INELIGIBLE" in BariatricPatient(34.0, True, False).evaluate_eligibility()
    print("bariatric_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
