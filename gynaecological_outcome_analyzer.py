"""DESI Infinity System - Gynaecological Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SurgicalMenopause:
    removed_both_ovaries: bool
    age: int

    def recommend_hrt(self) -> str:
        if self.removed_both_ovaries and self.age < 50:
            return "REQUIRED: Hormone Replacement Therapy (HRT) to prevent bone loss and CVD."
        if self.removed_both_ovaries and self.age >= 50:
            return "OPTIONAL: HRT indicated for severe symptoms."
        return "NOT INDICATED: Ovaries retained, natural hormones continue."

def self_test() -> bool:
    assert "REQUIRED" in SurgicalMenopause(True, 40).recommend_hrt()
    assert "NOT INDICATED" in SurgicalMenopause(False, 45).recommend_hrt()
    print("gynaecological_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
