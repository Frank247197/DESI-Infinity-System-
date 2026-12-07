"""DESI Infinity System - Reconstructive Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class TissueDefect:
    size_cm2: float
    is_weight_bearing: bool

    def select_reconstruction(self) -> str:
        if self.is_weight_bearing:
            return "RECONSTRUCTION: Free functional muscle transfer (e.g., Gracilis)."
        if self.size_cm2 > 100.0:
            return "RECONSTRUCTION: Free flap (e.g., ALT or latissimus dorsi)."
        elif self.size_cm2 > 20.0:
            return "RECONSTRUCTION: Pedicled flap."
        return "RECONSTRUCTION: Local flap or skin graft."

def self_test() -> bool:
    assert "Free flap" in TissueDefect(150.0, False).select_reconstruction()
    assert "skin graft" in TissueDefect(10.0, False).select_reconstruction()
    print("reconstructive_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
