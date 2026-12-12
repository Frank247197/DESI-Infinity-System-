"""ATLAS Physics Lab - Units and Constants (v6.2.0).

Defines standard SI units and fundamental physical constants.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass(frozen=True)
class PhysicalConstants:
    # Fundamental Constants (SI Units)
    SPEED_OF_LIGHT: float = 299792458.0 # m/s
    GRAVITATIONAL_CONSTANT: float = 6.67430e-11 # m^3 kg^-1 s^-2
    PLANCK_CONSTANT: float = 6.62607015e-34 # J s
    ELEMENTARY_CHARGE: float = 1.602176634e-19 # C
    ELECTRON_MASS: float = 9.1093837015e-31 # kg
    PROTON_MASS: float = 1.67262192369e-27 # kg
    
    # Standard Gravity
    G_EARTH: float = 9.80665 # m/s^2

CONSTANTS = PhysicalConstants()

def self_test() -> bool:
    assert CONSTANTS.SPEED_OF_LIGHT == 299792458.0
    assert CONSTANTS.G_EARTH == 9.80665
    assert CONSTANTS.PLANCK_CONSTANT > 0
    print("units_and_constants: OK")
    return True

if __name__ == "__main__": self_test()
