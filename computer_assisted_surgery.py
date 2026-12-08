"""DESI Infinity System - Computer Assisted Surgery (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CASRegistration:
    surface_match_error_mm: float
    is_patient_motion_detected: bool

    def check_readiness(self) -> str:
        if self.is_patient_motion_detected:
            return "ABORT: Patient movement detected. Re-register."
        if self.surface_match_error_mm > 1.5:
            return "WARNING: High registration error. Verify anatomical landmarks."
        return "READY: Registration accuracy within tolerance."

def self_test() -> bool:
    assert "ABORT" in CASRegistration(0.5, True).check_readiness()
    assert "READY" in CASRegistration(1.0, False).check_readiness()
    print("computer_assisted_surgery: OK")
    return True

if __name__ == "__main__": self_test()
