"""DESI Infinity System - Mathematical Cell Biology Engine (v6.2.0).

This engine demonstrates how ATLAS uses mathematics (calculus and physics)
to solve biological problems inside a cell, such as diffusion and osmosis.
"""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class CellDiffusion:
    molecule: str
    diffusion_coefficient: float # cm^2/s
    concentration_gradient: float # mol/cm^4
    area_cm2: float

    def calculate_flux(self) -> float:
        """Uses Fick's First Law of Diffusion: J = -D * (dC/dx) * A"""
        if self.diffusion_coefficient <= 0 or self.area_cm2 <= 0:
            raise ValueError("Physical constants must be positive")
        
        # We take the absolute value because flux magnitude is what matters
        flux = abs(self.diffusion_coefficient * self.concentration_gradient * self.area_cm2)
        return round(flux, 6)

@dataclass
class MembranePotential:
    sodium_inside: float
    sodium_outside: float
    temperature_kelvin: float

    def calculate_nernst_equation(self) -> float:
        """Calculates the electrical potential across a cell membrane (in mV)."""
        if self.sodium_inside <= 0 or self.sodium_outside <= 0:
            raise ValueError("Concentrations must be greater than zero")
        
        # Nernst Equation: E = (RT/zF) * ln([out]/[in])
        R = 8.314 # Gas constant
        z = 1 # Valence of Sodium
        F = 96485 # Faraday's constant
        
        # Calculate in Volts, then convert to mV
        E_volts = (R * self.temperature_kelvin / (z * F)) * math.log(self.sodium_outside / self.sodium_inside)
        return round(E_volts * 1000, 2)

def self_test() -> bool:
    # Test 1: Fick's Law (Math applied to cell biology)
    diffusion = CellDiffusion("O2", 2e-5, 1.5, 0.01)
    assert diffusion.calculate_flux() == 3e-7
    
    # Test 2: Nernst Equation (Math applied to electrophysiology)
    # At 310K (37C), with high sodium outside and low inside, potential should be positive.
    potential = MembranePotential(sodium_inside=15.0, sodium_outside=145.0, temperature_kelvin=310.0)
    assert potential.calculate_nernst_equation() == 60.62
    
    print("mathematical_cell_biology_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
