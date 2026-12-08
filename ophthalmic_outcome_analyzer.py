"""DESI Infinity System - Ophthalmic Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class VisualAcuityOutcome:
    preop_logmar: float
    postop_logmar: float

    def evaluate_success(self) -> str:
        # Lower logMAR is better (0.0 is 20/20 vision)
        improvement = self.preop_logmar - self.postop_logmar
        if improvement >= 0.3: # 3 lines of vision
            return "EXCELLENT: Significant visual improvement."
        if improvement > 0:
            return "GOOD: Modest visual improvement."
        return "POOR: No improvement or vision loss."

def self_test() -> bool:
    assert "EXCELLENT" in VisualAcuityOutcome(1.0, 0.5).evaluate_success()
    assert "POOR" in VisualAcuityOutcome(0.5, 0.6).evaluate_success()
    print("ophthalmic_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
