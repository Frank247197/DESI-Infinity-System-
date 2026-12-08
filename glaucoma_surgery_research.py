"""DESI Infinity System - Glaucoma Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class GlaucomaPlan:
    max_meds_failed: bool
    has_previous_surgery: bool

    def recommend_surgery(self) -> str:
        if self.has_previous_surgery:
            return "SURGERY: Glaucoma drainage device (Tube shunt)."
        if self.max_meds_failed:
            return "SURGERY: Trabeculectomy or Minimally Invasive Glaucoma Surgery (MIGS)."
        return "MEDICAL: Continue topical drops."

def self_test() -> bool:
    assert "Tube shunt" in GlaucomaPlan(True, True).recommend_surgery()
    assert "MIGS" in GlaucomaPlan(True, False).recommend_surgery()
    print("glaucoma_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
