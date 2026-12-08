"""DESI Infinity System - ENT Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class FacialNerveOutcome:
    house_brackmann_grade: int # 1 (normal) to 6 (total paralysis)

    def evaluate_recovery(self) -> str:
        if self.house_brackmann_grade == 1:
            return "EXCELLENT: Normal facial function."
        elif self.house_brackmann_grade <= 3:
            return "ACCEPTABLE: Mild to moderate dysfunction. Eye care required."
        return "POOR: Severe paralysis. Consider nerve grafting or sling procedure."

def self_test() -> bool:
    assert "EXCELLENT" in FacialNerveOutcome(1).evaluate_recovery()
    assert "POOR" in FacialNerveOutcome(5).evaluate_recovery()
    print("ent_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
