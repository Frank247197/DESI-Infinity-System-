"""DESI Infinity System - Colorectal Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class TumorLocation:
    distance_from_anal_verge_cm: float

    def determine_procedure(self) -> str:
        if self.distance_from_anal_verge_cm > 12.0:
            return "PROCEDURE: Right or Left Hemicolectomy."
        elif self.distance_from_anal_verge_cm > 5.0:
            return "PROCEDURE: Low Anterior Resection (LAR)."
        return "PROCEDURE: Abdominoperineal Resection (APR) with permanent stoma."

def self_test() -> bool:
    assert "APR" in TumorLocation(3.0).determine_procedure()
    assert "Hemicolectomy" in TumorLocation(15.0).determine_procedure()
    print("colorectal_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
