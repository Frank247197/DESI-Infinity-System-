"""DESI Infinity System - Liver Transplant Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LiverCandidate:
    meld_score: int # 6 to 40
    has_active_alcohol_use: bool

    def evaluate_eligibility(self) -> str:
        if self.has_active_alcohol_use:
            return "INELIGIBLE: Requires 6 months of documented sobriety."
        if self.meld_score >= 15:
            return "ELIGIBLE: MELD score indicates high risk of mortality, listed."
        return "MONITOR: MELD score too low for transplant."

def self_test() -> bool:
    assert "INELIGIBLE" in LiverCandidate(25, True).evaluate_eligibility()
    assert "ELIGIBLE" in LiverCandidate(20, False).evaluate_eligibility()
    print("liver_transplant_research: OK")
    return True

if __name__ == "__main__": self_test()
