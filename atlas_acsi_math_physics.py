"""DESI Infinity System - ATLAS ACSI Math & Physics (v6.2.0)."""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class Projectile:
    velocity_m_s: float
    angle_degrees: float

    def calculate_trajectory_range(self) -> float:
        # Range = (v^2 * sin(2*theta)) / g
        g = 9.81
        theta = math.radians(self.angle_degrees)
        return round((self.velocity_m_s ** 2 * math.sin(2 * theta)) / g, 2)

def self_test() -> bool:
    proj = Projectile(20.0, 45.0)
    assert proj.calculate_trajectory_range() == 40.77
    print("atlas_acsi_math_physics: OK")
    return True

if __name__ == "__main__": self_test()
