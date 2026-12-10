"""DESI Infinity System - ATLAS Lab Safety Monitor (v6.2.0).

AI watches the student's actions to prevent dangerous virtual accidents.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LabAction:
    action_type: str
    requires_ppe: bool

class LabSafetyMonitor:
    def check_action(self, action: LabAction, wearing_ppe: bool) -> str:
        if action.requires_ppe and not wearing_ppe:
            return "SAFETY VIOLATION: Lab session paused. Put on goggles and gloves immediately."
            
        if action.action_type == "heating_volatile_chemical" and not wearing_ppe:
            return "CRITICAL HAZARD: Fire risk. Evacuate virtual lab."
            
        return "SAFE: Proceed with experiment."

def self_test() -> bool:
    monitor = LabSafetyMonitor()
    assert "VIOLATION" in monitor.check_action(LabAction("pipetting_acid", True), False)
    assert "SAFE" in monitor.check_action(LabAction("pipetting_acid", True), True)
    print("atlas_lab_safety_monitor: OK")
    return True

if __name__ == "__main__": self_test()
