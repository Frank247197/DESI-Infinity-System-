"""DESI Infinity System - Laparoscopic Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Pneumoperitoneum:
    pressure_mmhg: float
    patient_has_copd: bool

    def safe_pressure(self) -> str:
        if self.patient_has_copd and self.pressure_mmhg > 12.0:
            return "DANGER: High pressure risks pneumothorax in COPD. Lower to 10mmHg."
        if self.pressure_mmhg > 15.0:
            return "WARNING: Standard pressure limit exceeded."
        return "SAFE: Pressure within normal limits."

def self_test() -> bool:
    assert "DANGER" in Pneumoperitoneum(14.0, True).safe_pressure()
    assert "SAFE" in Pneumoperitoneum(12.0, False).safe_pressure()
    print("laparoscopic_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
