"""DESI Infinity System - Navigation Assisted Surgery (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NavSystemDrift:
    time_since_registration_min: float
    landmark_error_mm: float

    def check_drift(self) -> str:
        if self.time_since_registration_min > 120 or self.landmark_error_mm > 2.0:
            return "RECALIBRATE: Navigation drift detected. Check reference frame."
        return "TRACKING: Navigation accurate."

def self_test() -> bool:
    assert "RECALIBRATE" in NavSystemDrift(130, 1.0).check_drift()
    assert "TRACKING" in NavSystemDrift(60, 1.0).check_drift()
    print("navigation_assisted_surgery: OK")
    return True

if __name__ == "__main__": self_test()
