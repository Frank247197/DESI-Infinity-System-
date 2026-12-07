"""DESI Infinity System - Peripheral Vascular Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class LimbIschemia:
    rutherford_class: int # 1 to 6

    def assess_limb_viability(self) -> str:
        if self.rutherford_class in (1, 2, 3):
            return "VIABLE: Revascularization within hours."
        if self.rutherford_class in (4, 5):
            return "THREATENED: Immediate revascularization required."
        return "IRREVERSIBLE: Primary amputation indicated."

def self_test() -> bool:
    assert "VIABLE" in LimbIschemia(2).assess_limb_viability()
    assert "IRREVERSIBLE" in LimbIschemia(6).assess_limb_viability()
    print("peripheral_vascular_research: OK")
    return True

if __name__ == "__main__": self_test()
