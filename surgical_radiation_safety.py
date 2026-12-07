"""DESI Infinity System - Surgical Radiation Safety (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class RadiationDose:
    patient_cumulative_mgy: float = 0.0
    staff_cumulative_msv: float = 0.0

class RadiationSafetyEngine:
    def __init__(self, max_patient_mgy: float = 500.0, max_staff_msv: float = 20.0) -> None:
        self.max_patient = max_patient_mgy
        self.max_staff = max_staff_msv
        self.doses: dict[str, RadiationDose] = {}

    def record_fluoroscopy(self, patient_id: str, mgy_dose: float, staff_msv_dose: float) -> None:
        """Logs intraoperative X-ray (C-arm) radiation exposure."""
        if mgy_dose < 0 or staff_msv_dose < 0:
            raise ValueError("Dose cannot be negative")
            
        if patient_id not in self.doses:
            self.doses[patient_id] = RadiationDose()
            
        d = self.doses[patient_id]
        d.patient_cumulative_mgy += mgy_dose
        d.staff_cumulative_msv += staff_msv_dose

        if d.patient_cumulative_mgy > self.max_patient:
            raise RuntimeError("CRITICAL: Patient radiation limit exceeded!")
        if d.staff_cumulative_msv > self.max_staff:
            raise RuntimeError("CRITICAL: Surgical staff radiation limit exceeded!")

def self_test() -> bool:
    safety = RadiationSafetyEngine(max_patient_mgy=100.0)
    
    safety.record_fluoroscopy("P1", 50.0, 1.0)
    assert safety.doses["P1"].patient_cumulative_mgy == 50.0
    
    safety.record_fluoroscopy("P1", 40.0, 1.0)
    assert safety.doses["P1"].patient_cumulative_mgy == 90.0
    
    try:
        safety.record_fluoroscopy("P1", 20.0, 1.0) # Exceeds 100.0
        raise AssertionError("Expected radiation limit error")
    except RuntimeError:
        pass
    print("surgical_radiation_safety: OK")
    return True

if __name__ == "__main__":
    self_test()
