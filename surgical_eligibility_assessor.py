"""DESI Infinity System - Surgical Eligibility Assessor (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class EligibilityProfile:
    age: int
    asa_score: int # 1 to 5
    has_informed_consent: bool

    def assess(self) -> str:
        if not self.has_informed_consent:
            return "DENIED: Missing informed consent."
        if self.asa_score >= 5:
            return "DENIED: Patient is moribund (ASA 5). Surgery not indicated."
        if self.age < 18:
            return "REVIEW: Pediatric case requires specialized clearance."
        return "ELIGIBLE: Cleared for surgical scheduling."

def self_test() -> bool:
    assert "DENIED" in EligibilityProfile(30, 2, False).assess()
    assert "DENIED" in EligibilityProfile(80, 5, True).assess()
    assert "ELIGIBLE" in EligibilityProfile(30, 2, True).assess()
    print("surgical_eligibility_assessor: OK")
    return True

if __name__ == "__main__": self_test()
