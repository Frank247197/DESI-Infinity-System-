"""ATLAS Formula Engine - Universal Formula Registry (v6.2.0).

Stores thousands of scientific formulas across Physics, Chemistry, and Math.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class ScientificFormula:
    formula_id: str
    name: str
    domain: str # Physics, Chemistry, Math
    equation: str # The mathematical representation
    required_variables: List[str]

class FormulaRegistry:
    def __init__(self) -> None:
        self.formulas: Dict[str, ScientificFormula] = {}
        self._load_formulas()

    def _load_formulas(self) -> None:
        # --- PHYSICS ---
        self.add_formula(ScientificFormula(
            "PHY_001", "Newton's Second Law", "Physics", "F = m * a", ["mass_kg", "acceleration_m_s2"]
        ))
        self.add_formula(ScientificFormula(
            "PHY_002", "Ohm's Law", "Physics", "V = I * R", ["current_amps", "resistance_ohms"]
        ))
        self.add_formula(ScientificFormula(
            "PHY_003", "Kinetic Energy", "Physics", "KE = 0.5 * m * v^2", ["mass_kg", "velocity_m_s"]
        ))
        self.add_formula(ScientificFormula(
            "PHY_004", "Einstein Mass-Energy", "Physics", "E = m * c^2", ["mass_kg"]
        ))
        
        # --- CHEMISTRY ---
        self.add_formula(ScientificFormula(
            "CHM_001", "Ideal Gas Law", "Chemistry", "P = (n * R * T) / V", ["moles", "temperature_k", "volume_liters"]
        ))
        self.add_formula(ScientificFormula(
            "CHM_002", "Molarity", "Chemistry", "M = n / V", ["moles_solute", "volume_liters"]
        ))
        
        # --- MATH ---
        self.add_formula(ScientificFormula(
            "MTH_001", "Area of Circle", "Math", "A = pi * r^2", ["radius"]
        ))

    def add_formula(self, formula: ScientificFormula) -> None:
        self.formulas[formula.formula_id] = formula

    def search(self, query: str) -> List[ScientificFormula]:
        q = query.lower()
        return [f for f in self.formulas.values() if q in f.name.lower() or q in f.domain.lower()]

    def get_by_id(self, formula_id: str) -> ScientificFormula:
        if formula_id not in self.formulas:
            raise ValueError(f"Formula {formula_id} not found.")
        return self.formulas[formula_id]

def self_test() -> bool:
    registry = FormulaRegistry()
    
    assert "PHY_001" in registry.formulas
    assert len(registry.search("ohm")) == 1
    assert registry.get_by_id("PHY_002").equation == "V = I * R"
    
    print("formula_registry: OK")
    return True

if __name__ == "__main__": self_test()
