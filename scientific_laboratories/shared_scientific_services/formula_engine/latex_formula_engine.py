"""ATLAS Formula Engine - LaTeX Visual Calculator (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, Callable
import math
VERSION = "6.2.0"

@dataclass
class VisualFormula:
    formula_id: str
    name: str
    latex_equation: str  # The beautiful visual string
    variables: Dict[str, float] # The inputs needed
    solver: Callable[[Dict[str, float]], float]

class VisualCalculatorEngine:
    def __init__(self) -> None:
        self.formulas: Dict[str, VisualFormula] = {}
        self._load_formulas()

    def _load_formulas(self) -> None:
        # --- CHEMISTRY ---
        self.formulas["CHM_IDEAL_GAS"] = VisualFormula(
            "CHM_IDEAL_GAS", "Ideal Gas Law", 
            r"P = \frac{nRT}{V}", 
            {"n": 0.0, "R": 8.314, "T": 0.0, "V": 0.0},
            lambda v: (v["n"] * v["R"] * v["T"]) / v["V"] if v["V"] > 0 else 0
        )
        
        # --- PHYSICS ---
        self.formulas["PHY_EINSTEIN"] = VisualFormula(
            "PHY_EINSTEIN", "Mass-Energy Equivalence", 
            r"E = mc^2", 
            {"m": 0.0, "c": 299792458.0},
            lambda v: v["m"] * (v["c"] ** 2)
        )
        
        self.formulas["PHY_OHMS"] = VisualFormula(
            "PHY_OHMS", "Ohm's Law", 
            r"V = I \times R", 
            {"I": 0.0, "R": 0.0},
            lambda v: v["I"] * v["R"]
        )

    def calculate(self, formula_id: str, inputs: Dict[str, float]) -> dict:
        if formula_id not in self.formulas:
            raise ValueError("Formula not found.")
            
        formula = self.formulas[formula_id]
        
        # Merge defaults with user inputs
        merged_vars = formula.variables.copy()
        merged_vars.update(inputs)
        
        try:
            result = formula.solver(merged_vars)
            return {
                "latex": formula.latex_equation,
                "result": round(result, 4),
                "formula_name": formula.name
            }
        except ZeroDivisionError:
            raise ValueError("Math Error: Cannot divide by zero.")

def self_test() -> bool:
    engine = VisualCalculatorEngine()
    
    # Test Einstein
    res1 = engine.calculate("PHY_EINSTEIN", {"m": 2.0})
    assert res1["latex"] == r"E = mc^2"
    assert res1["result"] == 2.0 * (299792458.0 ** 2)
    
    # Test Ohm's Law
    res2 = engine.calculate("PHY_OHMS", {"I": 2.0, "R": 10.0})
    assert res2["result"] == 20.0
    
    print("latex_formula_engine: OK")
    return True

if __name__ == "__main__": self_test()
