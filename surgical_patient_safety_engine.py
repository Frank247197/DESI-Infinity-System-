"""DESI Infinity System - Surgical Patient Safety Engine (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SafetyChecklist:
    timeout_completed: bool
    antibiotics_given: bool
    dvt_prophylaxis_given: bool

    def can_start_surgery(self) -> str:
        missing = []
        if not self.timeout_completed: missing.append("Time-out")
        if not self.antibiotics_given: missing.append("Antibiotics")
        if not self.dvt_prophylaxis_given: missing.append("DVT Prophylaxis")
        
        if missing:
            return f"HOLD: Missing {', '.join(missing)}."
        return "CLEARED: Proceed to OR."

def self_test() -> bool:
    assert "HOLD" in SafetyChecklist(False, True, True).can_start_surgery()
    assert "CLEARED" in SafetyChecklist(True, True, True).can_start_surgery()
    print("surgical_patient_safety_engine: OK")
    return True

if __name__ == "__main__": self_test()
