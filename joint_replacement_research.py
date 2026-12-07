"""DESI Infinity System - Joint Replacement Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class ArthroplastyPlan:
    bmi: float
    has_active_infection: bool

    def check_eligibility(self) -> str:
        if self.has_active_infection:
            return "CONTRAINDICATED: Treat infection before elective joint replacement."
        if self.bmi > 40.0:
            return "HIGH RISK: Severe obesity increases failure rate. Optimize weight first."
        return "ELIGIBLE: Proceed with Total Joint Arthroplasty."

def self_test() -> bool:
    assert "CONTRAINDICATED" in ArthroplastyPlan(30.0, True).check_eligibility()
    assert "HIGH RISK" in ArthroplastyPlan(45.0, False).check_eligibility()
    print("joint_replacement_research: OK")
    return True

if __name__ == "__main__": self_test()
