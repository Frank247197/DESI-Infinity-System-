"""DESI Infinity System - Surgical Navigation Simulator (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class NavigationPoint:
    x: float
    y: float
    z: float

class SurgicalNavigationSimulator:
    def __init__(self, registration_error_mm: float = 0.5) -> None:
        # Registration error is how far off the robot is from the MRI map
        if registration_error_mm < 0:
            raise ValueError("Error cannot be negative")
        self.error = registration_error_mm

    def map_image_to_robot(self, image_x: float, image_y: float, image_z: float) -> NavigationPoint:
        """Translates MRI coordinates to Robot coordinates (with simulated offset)."""
        # Simulating a spatial offset between the MRI bed and the Robot arm
        robot_x = image_x + self.error
        robot_y = image_y - self.error
        robot_z = image_z
        return NavigationPoint(round(robot_x, 3), round(robot_y, 3), round(robot_z, 3))

    def calculate_target_error(self, actual: NavigationPoint, target: NavigationPoint) -> float:
        """Calculates the distance between the tool tip and the target."""
        return round(((actual.x - target.x)**2 + (actual.y - target.y)**2 + (actual.z - target.z)**2)**0.5, 4)

def self_test() -> bool:
    nav = SurgicalNavigationSimulator(registration_error_mm=0.5)
    target_mri = NavigationPoint(10.0, 10.0, 10.0)
    
    # Robot moves to mapped coordinates
    robot_pos = nav.map_image_to_robot(10.0, 10.0, 10.0)
    assert robot_pos.x == 10.5 and robot_pos.y == 9.5
    
    # Check accuracy
    error = nav.calculate_target_error(robot_pos, target_mri)
    assert error > 0
    print("surgical_navigation_simulator: OK")
    return True

if __name__ == "__main__":
    self_test()
