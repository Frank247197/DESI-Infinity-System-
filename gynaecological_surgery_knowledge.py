"""DESI Infinity System - Gynaecological Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class HysterectomyPlan:
    has_cervical_dysplasia: bool
    uterus_enlarged: bool

    def choose_procedure(self) -> str:
        if self.has_cervical_dysplasia:
            return "PROCEDURE: Total Hysterectomy (remove cervix)."
        if self.uterus_enlarged:
            return "PROCEDURE: Abdominal Hysterectomy (or open)."
        return "PROCEDURE: Supracervical or Vaginal Hysterectomy."

def self_test() -> bool:
    assert "Total" in HysterectomyPlan(True, False).choose_procedure()
    assert "Vaginal" in HysterectomyPlan(False, False).choose_procedure()
    print("gynaecological_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
