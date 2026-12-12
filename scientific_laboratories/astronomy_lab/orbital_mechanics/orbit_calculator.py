"""ATLAS Astronomy Lab - Orbit Calculator (v6.2.0)."""
import math
VERSION = "6.2.0"

class OrbitCalculator:
    @staticmethod
    def calculate_orbital_velocity(central_mass_kg: float, radius_m: float) -> float:
        # v = sqrt(G * M / r)
        G = 6.67430e-11
        if radius_m <= 0: raise ValueError("Radius must be > 0.")
        return round(math.sqrt((G * central_mass_kg) / radius_m), 2)

def self_test() -> bool:
    # Earth orbit around Sun (1 AU = 1.496e11 m, Sun mass = 1.989e30 kg)
    v = OrbitCalculator.calculate_orbital_velocity(1.989e30, 1.496e11)
    assert v == 29784.62 # ~30 km/s
    print("orbit_calculator: OK")
    return True

if __name__ == "__main__": self_test()
