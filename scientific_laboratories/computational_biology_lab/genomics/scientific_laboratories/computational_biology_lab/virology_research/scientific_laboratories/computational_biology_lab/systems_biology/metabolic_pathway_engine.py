"""ATLAS Biology Lab - Metabolic Pathway Engine (v6.2.0)."""
from typing import Dict
VERSION = "6.2.0"

class MetabolicPathway:
    def __init__(self) -> None:
        self.enzymes: Dict[str, str] = {}

    def add_reaction(self, enzyme: str, substrate: str, product: str) -> None:
        self.enzymes[substrate] = f"{enzyme} converts {substrate} to {product}"

    def simulate_pathway(self, initial_substrate: str) -> str:
        if initial_substrate in self.enzymes:
            return self.enzymes[initial_substrate]
        return "No known pathway for this substrate."

def self_test() -> bool:
    path = MetabolicPathway()
    path.add_reaction("Hexokinase", "Glucose", "Glucose-6-Phosphate")
    assert "Hexokinase" in path.simulate_pathway("Glucose")
    print("metabolic_pathway_engine: OK")
    return True

if __name__ == "__main__": self_test()
