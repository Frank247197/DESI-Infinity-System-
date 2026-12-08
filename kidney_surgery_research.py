"""DESI Infinity System - Kidney Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RenalMass:
    size_cm: float
    is_exophytic: bool

    def recommend_resection(self) -> str:
        if self.size_cm < 4.0:
            return "SURGERY: Partial Nephrectomy (nephron-sparing)."
        if self.size_cm <= 7.0 and self.is_exophytic:
            return "SURGERY: Partial or Radical Nephrectomy depending on complexity."
        return "SURGERY: Radical Nephrectomy (total removal) indicated."

def self_test() -> bool:
    assert "Partial" in RenalMass(3.0, True).recommend_resection()
    assert "Radical" in RenalMass(8.0, False).recommend_resection()
    print("kidney_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
