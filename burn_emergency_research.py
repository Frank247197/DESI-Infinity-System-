"""DESI Infinity System - Burn Emergency Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class BurnResuscitation:
    weight_kg: float
    tbsa_pct: float

    def parkland_formula(self) -> str:
        """Calculates 24hr fluid requirement (4mL x kg x TBSA)."""
        if self.weight_kg <= 0 or not (0 <= self.tbsa_pct <= 100):
            raise ValueError("Invalid inputs")
        
        total_fluid_ml = 4.0 * self.weight_kg * self.tbsa_pct
        first_8_hrs = total_fluid_ml / 2.0
        return f"RESUSCITATION: Give {first_8_hrs} mL in first 8 hours, {first_8_hrs} mL in next 16 hours (Lactated Ringer's)."

def self_test() -> bool:
    # 70kg, 30% TBSA = 8400 mL total -> 4200 first 8 hrs
    assert "4200.0 mL" in BurnResuscitation(70.0, 30.0).parkland_formula()
    print("burn_emergency_research: OK")
    return True

if __name__ == "__main__": self_test()
