"""DESI Infinity System - Robotic Surgery Outcome Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RoboticOutcome:
    open_conversion: bool
    console_time_min: float

    def evaluate(self) -> str:
        if self.open_conversion:
            return "COMPLICATION: Converted to open surgery."
        if self.console_time_min > 300:
            return "WARNING: Prolonged console time. High surgeon fatigue."
        return "SUCCESS: Standard robotic completion."

def self_test() -> bool:
    assert "COMPLICATION" in RoboticOutcome(True, 120).evaluate()
    assert "SUCCESS" in RoboticOutcome(False, 180).evaluate()
    print("robotic_surgery_outcome_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
