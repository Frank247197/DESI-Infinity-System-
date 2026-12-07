"""DESI Infinity System - Orthopaedic Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class JointReplacementOutcome:
    harris_hip_score: int # 0-100
    has_periprosthetic_fracture: bool

    def evaluate(self) -> str:
        if self.has_periprosthetic_fracture:
            return "COMPLICATION: Periprosthetic fracture. Requires revision surgery."
        if self.harris_hip_score >= 90:
            return "EXCELLENT: Near-normal function."
        elif self.harris_hip_score >= 70:
            return "GOOD: Mild pain, functional."
        return "POOR: Significant pain or disability."

def self_test() -> bool:
    assert "EXCELLENT" in JointReplacementOutcome(95, False).evaluate()
    assert "COMPLICATION" in JointReplacementOutcome(80, True).evaluate()
    print("orthopaedic_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
