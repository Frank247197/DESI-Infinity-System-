"""ATLAS Career - Exam Field Calculator (v6.2.0).

A free, integrated calculator that adapts to the student's specific field.
"""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class CalculatorSession:
    candidate_id: str
    field: str
    is_allowed: bool = True

class FieldCalculator:
    def calculate_physics(self, velocity: float, time: float) -> float:
        # Distance = velocity * time
        return round(velocity * time, 4)

    def calculate_finance(self, principal: float, rate: float, time_years: float) -> float:
        # Compound Interest: A = P(1 + r)^t
        if rate < 0 or time_years < 0:
            raise ValueError("Rate and time cannot be negative.")
        return round(principal * ((1 + rate) ** time_years), 2)

    def calculate_medical_dosage(self, weight_kg: float, dose_mg_kg: float) -> float:
        # Simple weight-based dosing
        return round(weight_kg * dose_mg_kg, 2)

    def execute_calculation(self, session: CalculatorSession, calc_type: str, *args) -> str:
        if not session.is_allowed:
            return "ACCESS DENIED: Calculator is disabled for this exam."
            
        field_lower = session.field.lower()
        
        try:
            if field_lower == "physics" and calc_type == "distance":
                return f"RESULT: {self.calculate_physics(*args)} meters"
            elif field_lower == "finance" and calc_type == "compound_interest":
                return f"RESULT: ${self.calculate_finance(*args)}"
            elif field_lower == "medical" and calc_type == "dosage":
                return f"RESULT: {self.calculate_medical_dosage(*args)} mg"
            else:
                return "ERROR: Invalid calculation type for this field."
        except Exception as e:
            return f"CALC ERROR: {str(e)}"

def self_test() -> bool:
    calc = FieldCalculator()
    phys_session = CalculatorSession("C1", "physics")
    fin_session = CalculatorSession("C2", "finance")
    
    assert "300.0 meters" in calc.execute_calculation(phys_session, "distance", 10.0, 30.0)
    assert "$110.25" in calc.execute_calculation(fin_session, "compound_interest", 100.0, 0.05, 2.0)
    print("exam_field_calculator: OK")
    return True

if __name__ == "__main__": self_test()
