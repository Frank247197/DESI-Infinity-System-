"""DESI Infinity System - Nose Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SeptalDeviation:
    causes_obstruction: bool
    has_cosmetic_deformity: bool

    def recommend_procedure(self) -> str:
        if self.causes_obstruction and self.has_cosmetic_deformity:
            return "PROCEDURE: Septorhinoplasty (functional + cosmetic)."
        elif self.causes_obstruction:
            return "PROCEDURE: Septoplasty (functional only)."
        return "CONSERVATIVE: Medical management (steroid sprays)."

def self_test() -> bool:
    assert "Septorhinoplasty" in SeptalDeviation(True, True).recommend_procedure()
    assert "Septoplasty" in SeptalDeviation(True, False).recommend_procedure()
    print("nose_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
