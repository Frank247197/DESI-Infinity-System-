"""DESI Infinity System - Bladder Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class BladderTumor:
    invades_muscle: bool
    is_bcg_refractory: bool

    def surgical_management(self) -> str:
        if self.invades_muscle:
            return "SURGERY: Radical Cystectomy (with urinary diversion)."
        if self.is_bcg_refractory:
            return "SURGERY: Cystectomy recommended (BCG failed)."
        return "SURGERY: Transurethral Resection of Bladder Tumor (TURBT)."

def self_test() -> bool:
    assert "Radical Cystectomy" in BladderTumor(True, False).surgical_management()
    assert "TURBT" in BladderTumor(False, False).surgical_management()
    print("bladder_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
