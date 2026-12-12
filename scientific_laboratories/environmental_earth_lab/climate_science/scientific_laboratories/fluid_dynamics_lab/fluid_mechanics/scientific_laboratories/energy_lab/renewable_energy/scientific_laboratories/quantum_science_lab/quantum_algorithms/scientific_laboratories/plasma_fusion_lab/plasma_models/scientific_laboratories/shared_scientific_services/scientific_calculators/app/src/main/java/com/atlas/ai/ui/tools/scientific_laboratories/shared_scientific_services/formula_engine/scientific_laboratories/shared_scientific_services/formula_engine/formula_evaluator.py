"""ATLAS Formula Engine - Formula Evaluator (v6.2.0).

Safely evaluates scientific formulas using user-provided variables.
"""
import math
from typing import Dict
from scientific_laboratories.shared_scientific_services.formula_engine.formula_registry import FormulaRegistry
VERSION = "6.2.0"

class FormulaEvaluator:
    def __init__(self) -> None:
        self.registry = FormulaRegistry()

    def evaluate(self, formula_id: str, variables: Dict[str, float]) -> float:
        """Evaluates the formula by replacing variable names with values."""
        formula = self.registry.get_by_id(formula_id)
        
        # 1. Validate that all required variables are provided
        for var in formula.required_variables:
            if var not in variables:
                raise ValueError(f"Missing required variable: {var}")

        # 2. Build the mathematical expression
        expression = formula.equation.split("=")[1].strip()
        
        # Replace variable names with actual numbers
        for var_name, value in variables.items():
            expression = expression.replace(var_name, str(value))
            
        # Replace math constants
        expression = expression.replace("pi", str(math.pi))
        expression = expression.replace("c^2", str(299792458**2)) # Speed of light squared
        
        # 3. Safely evaluate the math string
        try:
            # We use eval here with a restricted global dictionary for safety
            result = eval(expression, {"__builtins__": None}, {"math": math})
            return round(float(result), 6)
        except Exception as e:
            raise ValueError(f"Calculation error: {str(e)}")

def self_test() -> bool:
    evaluator = FormulaEvaluator()
    
    # Test Ohm's Law: V = I * R (2 Amps * 5 Ohms = 10 Volts)
    result_v = evaluator.evaluate("PHY_002", {"current_amps": 2.0, "resistance_ohms": 5.0})
    assert result_v == 10.0
    
    # Test Einstein: E = m * c^2 (1kg * c^2)
    result_e = evaluator.evaluate("PHY_004", {"mass_kg": 1.0})
    assert result_e == 8.987551787368176e+16
    
    # Test Area of Circle: pi * r^2 (r = 2)
    result_area = evaluator.evaluate("MTH_001", {"radius": 2.0})
    assert result_area == 12.566371
    
    print("formula_evaluator: OK")
    return True

if __name__ == "__main__": self_test()
