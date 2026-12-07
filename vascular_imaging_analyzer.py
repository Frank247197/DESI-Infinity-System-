"""DESI Infinity System - Vascular Imaging Analyzer (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class DopplerScan:
    peak_systolic_velocity_cm_s: float

    def check_stenosis(self) -> str:
        if self.peak_systolic_velocity_cm_s < 150:
            return "NORMAL/MILD: < 50% stenosis."
        elif self.peak_systolic_velocity_cm_s < 250:
            return "MODERATE: 50-69% stenosis."
        return "SEVERE: > 70% stenosis."

def self_test() -> bool:
    assert "SEVERE" in DopplerScan(300.0).check_stenosis()
    assert "NORMAL" in DopplerScan(100.0).check_stenosis()
    print("vascular_imaging_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
