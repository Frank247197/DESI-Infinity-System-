"""ATLAS Chemistry Lab - Molarity Calculator (v6.2.0)."""
VERSION = "6.2.0"

class MolarityCalculator:
    @staticmethod
    def calculate_molarity(moles_solute: float, volume_liters: float) -> float:
        # M = moles / liters
        if volume_liters <= 0:
            raise ValueError("Volume must be greater than 0.")
        return round(moles_solute / volume_liters, 4)

    @staticmethod
    def calculate_dilution(c1: float, v1: float, v2: float) -> float:
        # C1V1 = C2V2 -> C2 = (C1*V1)/V2
        if v2 <= 0: raise ValueError("Final volume must be > 0.")
        return round((c1 * v1) / v2, 4)

def self_test() -> bool:
    assert MolarityCalculator.calculate_molarity(0.5, 2.0) == 0.25
    assert MolarityCalculator.calculate_dilution(2.0, 1.0, 4.0) == 0.5
    print("molarity_calculator: OK")
    return True

if __name__ == "__main__": self_test()
