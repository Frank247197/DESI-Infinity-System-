"""DESI Infinity System - Surgeon Technique Comparator (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TechniqueStats:
    surgeon_id: str
    technique_name: str
    success_rate: float

    def compare(self, other: "TechniqueStats") -> str:
        if self.success_rate > other.success_rate:
            return f"{self.surgeon_id}'s technique is superior."
        elif self.success_rate < other.success_rate:
            return f"{other.surgeon_id}'s technique is superior."
        return "EQUIVALENT: Both have the same success rate."

def self_test() -> bool:
    t1 = TechniqueStats("S1", "Lap", 90.0)
    t2 = TechniqueStats("S2", "Open", 85.0)
    assert "S1" in t1.compare(t2)
    print("surgeon_technique_comparator: OK")
    return True

if __name__ == "__main__": self_test()
