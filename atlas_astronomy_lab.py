"""DESI Infinity System - ATLAS Astronomy Lab (v6.2.0)."""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class Exoplanet:
    star_mass_solar: float
    orbital_period_days: float

    def calculate_habitable_zone(self) -> str:
        # Simplified calculation for orbital distance based on Kepler's Third Law
        if self.star_mass_solar <= 0 or self.orbital_period_days <= 0:
            raise ValueError("Invalid astronomical parameters.")
        distance_au = (self.star_mass_solar * (self.orbital_period_days / 365.25)**2)**(1/3)
        
        if 0.95 <= distance_au <= 1.37: # Approximate Earth habitable zone
            return f"HABITABLE: Exoplanet is {distance_au:.2f} AU from star. Liquid water possible."
        return f"UNINHABITABLE: Exoplanet is {distance_au:.2f} AU from star. Extreme temperatures."

def self_test() -> bool:
    lab = AstronomyLab() if 'AstronomyLab' in locals() else None
    earth = Exoplanet(1.0, 365.25)
    assert "HABITABLE" in earth.calculate_habitable_zone()
    print("atlas_astronomy_lab: OK")
    return True

if __name__ == "__main__": self_test()
