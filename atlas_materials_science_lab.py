"""DESI Infinity System - ATLAS Materials Science Lab (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Material:
    name: str
    yield_strength_mpa: float
    density_g_cm3: float

    def evaluate_for_aerospace(self) -> str:
        # High strength, low density is ideal
        ratio = self.yield_strength_mpa / self.density_g_cm3
        if ratio > 100.0:
            return f"APPROVED: {self.name} has an excellent strength-to-weight ratio ({ratio:.1f}). Suitable for aerospace."
        return f"REJECTED: {self.name} is too heavy or weak for aerospace ({ratio:.1f})."

def self_test() -> bool:
    titanium = Material("Titanium Alloy", 900.0, 4.5) # Ratio 200
    steel = Material("Steel", 400.0, 8.0) # Ratio 50
    assert "APPROVED" in titanium.evaluate_for_aerospace()
    assert "REJECTED" in steel.evaluate_for_aerospace()
    print("atlas_materials_science_lab: OK")
    return True

if __name__ == "__main__": self_test()
