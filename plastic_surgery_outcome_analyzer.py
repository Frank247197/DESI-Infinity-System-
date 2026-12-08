"""DESI Infinity System - Plastic Surgery Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class FlapOutcome:
    capillary_refill_sec: int
    tissue_color: str # pink, pale, blue

    def assess_viability(self) -> str:
        if self.capillary_refill_sec > 3 or self.tissue_color.lower() == "blue":
            return "CRITICAL: Venous congestion. Return to OR immediately."
        if self.capillary_refill_sec < 1 or self.tissue_color.lower() == "pale":
            return "WARNING: Arterial insufficiency. Check pedicle."
        return "HEALTHY: Flap is well-perfused."

def self_test() -> bool:
    assert "CRITICAL" in FlapOutcome(4, "blue").assess_viability()
    assert "HEALTHY" in FlapOutcome(2, "pink").assess_viability()
    print("plastic_surgery_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
