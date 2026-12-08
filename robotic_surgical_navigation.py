"""DESI Infinity System - Robotic Surgical Navigation (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class NavigationUpdate:
    tool_tip_mm: tuple
    target_mm: tuple

class SurgicalNavigation:
    def calculate_error(self, update: NavigationUpdate) -> float:
        return round(((update.tool_tip_mm[0] - update.target_mm[0])**2 + (update.tool_tip_mm[1] - update.target_mm[1])**2)**0.5, 3)

    def guide_surgeon(self, error_mm: float) -> str:
        if error_mm < 0.5: return "PERFECT: On target."
        if error_mm < 2.0: return "ADJUST: Move slightly closer."
        return "WARNING: Off target. Recalibrate."

def self_test() -> bool:
    nav = SurgicalNavigation()
    assert nav.calculate_error(NavigationUpdate((0, 0), (3, 4))) == 5.0
    assert "WARNING" in nav.guide_surgeon(5.0)
    print("robotic_surgical_navigation: OK")
    return True

if __name__ == "__main__": self_test()
