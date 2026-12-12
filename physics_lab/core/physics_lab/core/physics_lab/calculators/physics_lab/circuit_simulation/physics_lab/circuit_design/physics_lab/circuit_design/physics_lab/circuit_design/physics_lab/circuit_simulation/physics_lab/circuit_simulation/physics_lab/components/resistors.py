"""ATLAS Physics Lab - Resistors (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Resistor:
    name: str
    resistance_ohms: float
    tolerance_pct: float = 5.0
    power_rating_watts: float = 0.25

    def calculate_power_dissipation(self, voltage: float) -> float:
        # P = V^2 / R
        if self.resistance_ohms <= 0: raise ValueError("Resistance must be > 0.")
        return round((voltage ** 2) / self.resistance_ohms, 4)

    def is_power_exceeded(self, voltage: float) -> bool:
        return self.calculate_power_dissipation(voltage) > self.power_rating_watts

def self_test() -> bool:
    r = Resistor("R1", 100.0, power_rating_watts=0.25)
    assert r.calculate_power_dissipation(5.0) == 0.25
    assert r.is_power_exceeded(10.0) is True # 1W > 0.25W
    print("resistors: OK")
    return True

if __name__ == "__main__": self_test()
