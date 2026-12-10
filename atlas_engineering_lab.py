"""DESI Infinity System - ATLAS Engineering Lab (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Circuit:
    voltage_v: float
    resistance_ohms: float

    def calculate_current(self) -> str:
        if self.resistance_ohms <= 0:
            return "ERROR: Short circuit! Resistance cannot be zero."
        # Ohm's Law: I = V / R
        current_amps = self.voltage_v / self.resistance_ohms
        return f"MEASUREMENT: Current is {current_amps:.2f} Amps."

def self_test() -> bool:
    lab = Circuit(12.0, 4.0)
    assert "3.00 Amps" in lab.calculate_current()
    print("atlas_engineering_lab: OK")
    return True

if __name__ == "__main__": self_test()
