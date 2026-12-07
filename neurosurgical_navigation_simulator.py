"""DESI Infinity System - Neurosurgical Navigation Simulator (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Coordinate3D:
    x: float
    y: float
    z: float

class NeurosurgicalNavigation:
    def calculate_trajectory_error(self, planned_target: Coordinate3D, actual_tool: Coordinate3D) -> float:
        """Calculates the distance (in mm) between the planned target and actual tool tip."""
        distance = ((planned_target.x - actual_tool.x)**2 + 
                    (planned_target.y - actual_tool.y)**2 + 
                    (planned_target.z - actual_tool.z)**2)**0.5
        return round(distance, 3)

    def is_trajectory_acceptable(self, error_mm: float, max_error_mm: float = 1.5) -> bool:
        """Stereotactic procedures (like DBS) require sub-millimeter or 1-2mm accuracy."""
        if error_mm < 0 or max_error_mm <= 0:
            raise ValueError("Error metrics must be positive")
        return error_mm <= max_error_mm

def self_test() -> bool:
    nav = NeurosurgicalNavigation()
    target = Coordinate3D(10.0, 10.0, 10.0)
    tool = Coordinate3D(10.5, 10.5, 10.5)
    
    error = nav.calculate_trajectory_error(target, tool)
    assert error == 0.866
    assert nav.is_trajectory_acceptable(error) is True
    
    assert nav.is_trajectory_acceptable(2.0) is False
    print("neurosurgical_navigation_simulator: OK")
    return True

if __name__ == "__main__":
    self_test()
