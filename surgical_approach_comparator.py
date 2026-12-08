"""DESI Infinity System - Surgical Approach Comparator (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ApproachMetrics:
    approach_name: str
    recovery_days: int
    cost_usd: float

    def compare(self, other: "ApproachMetrics") -> str:
        if self.recovery_days < other.recovery_days and self.cost_usd < other.cost_usd:
            return f"WINNER: {self.approach_name} is faster and cheaper."
        return f"TRADEOFF: Compare specific patient needs."

def self_test() -> bool:
    a1 = ApproachMetrics("Lap", 3, 5000)
    a2 = ApproachMetrics("Open", 7, 7000)
    assert "WINNER" in a1.compare(a2)
    print("surgical_approach_comparator: OK")
    return True

if __name__ == "__main__": self_test()
