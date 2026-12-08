"""DESI Infinity System - Surgical Method Comparison Engine (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class OutcomeComparison:
    method_a_success_pct: float
    method_b_success_pct: float

    def statistical_winner(self) -> str:
        if abs(self.method_a_success_pct - self.method_b_success_pct) < 5.0:
            return "EQUIVALENT: Success rates are statistically similar."
        if self.method_a_success_pct > self.method_b_success_pct:
            return "METHOD A: Higher success rate."
        return "METHOD B: Higher success rate."

def self_test() -> bool:
    assert "EQUIVALENT" in OutcomeComparison(90.0, 88.0).statistical_winner()
    assert "METHOD A" in OutcomeComparison(95.0, 80.0).statistical_winner()
    print("surgical_method_comparison_engine: OK")
    return True

if __name__ == "__main__": self_test()
