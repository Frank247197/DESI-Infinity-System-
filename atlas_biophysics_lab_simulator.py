"""DESI Infinity System - ATLAS Biophysics Lab Simulator (v6.2.0).

Allows students to run physics simulations on biological systems.
Example: Calculating the energy required to stretch a cell membrane.
"""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class CellMembrane:
    surface_area_um2: float
    spring_constant_nm: float # k (stiffness)

class BiophysicsLab:
    def calculate_stretching_energy(self, membrane: CellMembrane, stretch_distance_nm: float) -> str:
        if membrane.spring_constant_nm <= 0 or stretch_distance_nm <= 0:
            return "ERROR: Invalid physical parameters."
            
        # Hooke's Law Energy: E = 0.5 * k * x^2
        energy_joules = 0.5 * membrane.spring_constant_nm * (stretch_distance_nm ** 2)
        
        return f"SIMULATION: To stretch the membrane {stretch_distance_nm}nm requires {energy_joules} Joules of energy."

def self_test() -> bool:
    lab = BiophysicsLab()
    membrane = CellMembrane(10.0, 5.0)
    assert "Joules of energy" in lab.calculate_stretching_energy(membrane, 2.0)
    print("atlas_biophysics_lab_simulator: OK")
    return True

if __name__ == "__main__": self_test()
