"""DESI Infinity System - ATLAS Paleontology Lab (v6.2.0)."""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class Fossil:
    carbon14_remaining_pct: float

    def calculate_age(self) -> str:
        # Carbon-14 half-life is 5,730 years
        if self.carbon14_remaining_pct <= 0 or self.carbon14_remaining_pct > 100:
            return "ERROR: Invalid carbon percentage."
            
        age = - (5730 / math.log(2)) * math.log(self.carbon14_remaining_pct / 100.0)
        return f"DATING: Fossil is approximately {age:.0f} years old."

def self_test() -> bool:
    fossil = Fossil(50.0) # 1 half-life
    assert "5730 years old" in fossil.calculate_age()
    print("atlas_paleontology_lab: OK")
    return True

if __name__ == "__main__": self_test()
