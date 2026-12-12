"""ATLAS Physics Lab - Physics Engine (v6.2.0).

Core calculation engine for classical mechanics and kinematics.
"""
from dataclasses import dataclass
from physics_lab.core.units_and_constants import CONSTANTS
VERSION = "6.2.0"

@dataclass
class Mechanics:
    mass_kg: float
    velocity_m_s: float = 0.0
    height_m: float = 0.0

    def calculate_kinetic_energy(self) -> float:
        # KE = 0.5 * m * v^2
        if self.mass_kg < 0:
            raise ValueError("Mass cannot be negative.")
        return round(0.5 * self.mass_kg * (self.velocity_m_s ** 2), 4)

    def calculate_potential_energy(self) -> float:
        # PE = m * g * h
        return round(self.mass_kg * CONSTANTS.G_EARTH * self.height_m, 4)

    def calculate_force(self, acceleration_m_s2: float) -> float:
        # F = m * a (Newton's Second Law)
        return round(self.mass_kg * acceleration_m_s2, 4)

def self_test() -> bool:
    obj = Mechanics(mass_kg=10.0, velocity_m_s=5.0, height_m=10.0)
    
    assert obj.calculate_kinetic_energy() == 125.0
    assert obj.calculate_potential_energy() == 980.665
    assert obj.calculate_force(2.0) == 20.0
    
    print("physics_engine: OK")
    return True

if __name__ == "__main__": self_test()
