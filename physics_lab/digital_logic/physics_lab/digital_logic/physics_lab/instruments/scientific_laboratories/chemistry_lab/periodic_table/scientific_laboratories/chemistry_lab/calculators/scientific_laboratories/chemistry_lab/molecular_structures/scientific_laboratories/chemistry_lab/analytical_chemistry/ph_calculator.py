"""ATLAS Chemistry Lab - pH Calculator (v6.2.0)."""
import math
VERSION = "6.2.0"

class PHCalculator:
    @staticmethod
    def calculate_ph(h_concentration: float) -> float:
        # pH = -log10([H+])
        if h_concentration <= 0:
            raise ValueError("H+ concentration must be > 0.")
        return round(-math.log10(h_concentration), 2)

    @staticmethod
    def calculate_poh(oh_concentration: float) -> float:
        if oh_concentration <= 0:
            raise ValueError("OH- concentration must be > 0.")
        return round(-math.log10(oh_concentration), 2)

def self_test() -> bool:
    assert PHCalculator.calculate_ph(0.001) == 3.0
    assert PHCalculator.calculate_poh(0.01) == 2.0
    print("ph_calculator: OK")
    return True

if __name__ == "__main__": self_test()
