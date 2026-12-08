"""DESI Infinity System - Refractive Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RefractiveCandidate:
    corneal_thickness_um: float
    has_dry_eye: bool

    def eligibility(self) -> str:
        if self.corneal_thickness_um < 500.0:
            return "INELIGIBLE: Cornea too thin for LASIK (risk of ectasia)."
        if self.has_dry_eye:
            return "CAUTION: Severe dry eye may worsen. Consider PRK or SMILE."
        return "ELIGIBLE: Good candidate for LASIK."

def self_test() -> bool:
    assert "INELIGIBLE" in RefractiveCandidate(480.0, False).eligibility()
    assert "ELIGIBLE" in RefractiveCandidate(550.0, False).eligibility()
    print("refractive_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
