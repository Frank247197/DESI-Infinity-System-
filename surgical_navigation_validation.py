"""DESI Infinity System - Surgical Navigation Validation (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NavValidation:
    fiducial_registration_error_mm: float
    surface_registration_error_mm: float

    def is_cleared(self) -> str:
        if self.fiducial_registration_error_mm > 2.0 or self.surface_registration_error_mm > 3.0:
            return "FAILED: Registration error too high. Re-register patient."
        return "PASSED: Navigation system cleared for use."

def self_test() -> bool:
    assert "FAILED" in NavValidation(2.5, 1.0).is_cleared()
    assert "PASSED" in NavValidation(1.0, 1.5).is_cleared()
    print("surgical_navigation_validation: OK")
    return True

if __name__ == "__main__": self_test()
