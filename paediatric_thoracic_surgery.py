"""DESI Infinity System - Paediatric Thoracic Surgery (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CDHProfile:
    liver_up: bool
    oxygen_saturation: float

    def severity(self) -> str:
        if self.liver_up and self.oxygen_saturation < 85.0:
            return "SEVERE: High mortality risk. Consider ECMO."
        return "MODERATE: Standard ventilation and delayed repair."

def self_test() -> bool:
    assert "SEVERE" in CDHProfile(True, 80.0).severity()
    assert "MODERATE" in CDHProfile(False, 95.0).severity()
    print("paediatric_thoracic_surgery: OK")
    return True

if __name__ == "__main__": self_test()
