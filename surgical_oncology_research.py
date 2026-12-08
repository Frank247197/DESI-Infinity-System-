"""DESI Infinity System - Surgical Oncology Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TumorMargins:
    closest_margin_mm: float
    is_carcinoma_in_situ: bool

    def evaluate_margin(self) -> str:
        if self.closest_margin_mm < 0:
            return "R1 RESECTION: Microscopic tumor at margin. Re-excision required."
        if self.is_carcinoma_in_situ and self.closest_margin_mm < 2.0:
            return "CLOSE: Margin < 2mm for DCIS. Consider re-excision."
        return "R0 RESECTION: Negative margins. Clear."

def self_test() -> bool:
    assert "R1 RESECTION" in TumorMargins(-1.0, False).evaluate_margin()
    assert "R0 RESECTION" in TumorMargins(5.0, False).evaluate_margin()
    print("surgical_oncology_research: OK")
    return True

if __name__ == "__main__": self_test()
