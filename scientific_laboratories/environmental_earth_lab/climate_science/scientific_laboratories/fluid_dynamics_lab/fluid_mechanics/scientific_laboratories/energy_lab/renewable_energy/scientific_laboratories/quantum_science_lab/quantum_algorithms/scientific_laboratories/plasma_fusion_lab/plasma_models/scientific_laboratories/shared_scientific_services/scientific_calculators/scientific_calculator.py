"""ATLAS Shared Services - Universal Scientific Calculator (v6.2.0).

Handles advanced math, trigonometry, logarithms, and scientific functions.
"""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

@dataclass
class ScientificCalculator:
    
    @staticmethod
    def calculate_sin(angle_degrees: float) -> float:
        """Calculates sine using degrees."""
        return round(math.sin(math.radians(angle_degrees)), 6)

    @staticmethod
    def calculate_cos(angle_degrees: float) -> float:
        return round(math.cos(math.radians(angle_degrees)), 6)

    @staticmethod
    def calculate_tan(angle_degrees: float) -> float:
        # Handle 90, 270 degrees where tan is undefined
        if angle_degrees % 180 == 90:
            raise ValueError("Tangent is undefined at 90 and 270 degrees.")
        return round(math.tan(math.radians(angle_degrees)), 6)

    @staticmethod
    def calculate_log10(value: float) -> float:
        if value <= 0:
            raise ValueError("Logarithm base 10 requires a positive number.")
        return round(math.log10(value), 6)

    @staticmethod
    def calculate_natural_log(value: float) -> float:
        if value <= 0:
            raise ValueError("Natural log requires a positive number.")
        return round(math.log(value), 6)

    @staticmethod
    def calculate_square_root(value: float) -> float:
        if value < 0:
            raise ValueError("Cannot calculate square root of a negative number.")
        return round(math.sqrt(value), 6)

    @staticmethod
    def calculate_power(base: float, exponent: float) -> float:
        try:
            return round(math.pow(base, exponent), 6)
        except OverflowError:
            raise ValueError("Calculation resulted in an overflow.")

def self_test() -> bool:
    calc = ScientificCalculator()
    
    # Trigonometry
    assert calc.calculate_sin(30) == 0.5
    assert calc.calculate_cos(60) == 0.5
    
    # Logarithms
    assert calc.calculate_log10(100) == 2.0
    assert calc.calculate_natural_log(math.e) == 1.0
    
    # Roots and Powers
    assert calc.calculate_square_root(16) == 4.0
    assert calc.calculate_power(2, 3) == 8.0
    
    print("scientific_calculator: OK")
    return True

if __name__ == "__main__": self_test()
