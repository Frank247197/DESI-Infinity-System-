"""ATLAS Physics Lab - AC Analysis (v6.2.0)."""
from dataclasses import dataclass
import math
VERSION = "6.2.0"

class ACAnalysis:
    @staticmethod
    def calculate_impedance(resistance: float, inductance_h: float, frequency_hz: float) -> float:
        # Z = sqrt(R^2 + (2*pi*f*L)^2)
        if frequency_hz < 0: raise ValueError("Frequency cannot be negative.")
        xl = 2 * math.pi * frequency_hz * inductance_h
        z = math.sqrt((resistance ** 2) + (xl ** 2))
        return round(z, 4)

def self_test() -> bool:
    # R=10, L=0.1, F=50 -> XL = 31.4159 -> Z = sqrt(100 + 986.96) = 32.97
    z = ACAnalysis.calculate_impedance(10.0, 0.1, 50.0)
    assert z == 32.9693
    print("ac_analysis: OK")
    return True

if __name__ == "__main__": self_test()
