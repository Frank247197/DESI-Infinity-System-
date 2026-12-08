"""DESI Infinity System - Paediatric Trauma Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SplenicInjury:
    aast_grade: int # 1 to 5
    hemodynamically_stable: bool

    def management(self) -> str:
        if self.hemodynamically_stable and self.aast_grade <= 3:
            return "NON-OPERATIVE: Bed rest, serial hemoglobin checks."
        return "OPERATIVE: Exploratory laparotomy or angioembolization."

def self_test() -> bool:
    assert "NON-OPERATIVE" in SplenicInjury(2, True).management()
    assert "OPERATIVE" in SplenicInjury(4, False).management()
    print("paediatric_trauma_research: OK")
    return True

if __name__ == "__main__": self_test()
