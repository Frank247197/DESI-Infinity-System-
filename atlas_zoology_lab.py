"""DESI Infinity System - ATLAS Zoology Lab (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Animal:
    species: str
    mass_kg: float
    is_endotherm: bool

    def calculate_metabolic_rate(self) -> str:
        # Kleiber's Law (simplified): BMR ~ Mass^0.75
        bmr = 70 * (self.mass_kg ** 0.75)
        
        if self.is_endotherm:
            return f"METABOLIC RATE: {self.species} requires {bmr:.1f} kcal/day to maintain body heat."
        return f"METABOLIC RATE: {self.species} requires only {bmr * 0.2:.1f} kcal/day (ectotherm)."

def self_test() -> bool:
    lion = Animal("Lion", 190.0, True)
    snake = Animal("Python", 20.0, False)
    assert "kcal/day" in lion.calculate_metabolic_rate()
    assert "ectotherm" in snake.calculate_metabolic_rate()
    print("atlas_zoology_lab: OK")
    return True

if __name__ == "__main__": self_test()
