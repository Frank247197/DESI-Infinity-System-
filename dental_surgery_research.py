"""DESI Infinity System - Dental Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class WisdomTooth:
    is_impacted: bool
    is_infected: bool
    near_inferior_alveolar_nerve: bool

    def extraction_urgency(self) -> str:
        if self.is_infected:
            return "URGENT: Antibiotics then extraction (risk of Ludwig's angina)."
        if self.near_inferior_alveolar_nerve:
            return "COMPLEX: High risk of nerve injury. CBCT scan required."
        if self.is_impacted:
            return "ELECTIVE: Surgical extraction."
        return "NO SURGERY: Monitor."

def self_test() -> bool:
    assert "URGENT" in WisdomTooth(True, True, False).extraction_urgency()
    assert "COMPLEX" in WisdomTooth(True, False, True).extraction_urgency()
    print("dental_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
