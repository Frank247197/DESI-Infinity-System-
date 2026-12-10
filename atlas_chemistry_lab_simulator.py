"""DESI Infinity System - ATLAS Chemistry Lab Simulator (v6.2.0).

Allows students to mix virtual chemicals and calculates the reaction
based on real chemical principles (simplified).
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Chemical:
    formula: str
    ph_level: float
    volume_ml: float

class ChemistryLab:
    def mix_solutions(self, chem_a: Chemical, chem_b: Chemical) -> str:
        if chem_a.volume_ml <= 0 or chem_b.volume_ml <= 0:
            return "ERROR: Volumes must be greater than zero."
            
        # Simplified acid-base neutralization logic
        if chem_a.formula == "HCl" and chem_b.formula == "NaOH":
            total_vol = chem_a.volume_ml + chem_b.volume_ml
            return f"REACTION: Neutralization occurred. Created {total_vol}mL of Salt Water (NaCl + H2O). pH is now 7.0 (Neutral)."
            
        if chem_a.ph_level < 3.0 or chem_b.ph_level < 3.0:
            return "WARNING: Highly acidic mixture. Ensure proper PPE."
            
        return "REACTION: No violent reaction observed. Mixture is stable."

def self_test() -> bool:
    lab = ChemistryLab()
    acid = Chemical("HCl", ph_level=1.0, volume_ml=50.0)
    base = Chemical("NaOH", ph_level=13.0, volume_ml=50.0)
    
    assert "Neutral" in lab.mix_solutions(acid, base)
    print("atlas_chemistry_lab_simulator: OK")
    return True

if __name__ == "__main__": self_test()
