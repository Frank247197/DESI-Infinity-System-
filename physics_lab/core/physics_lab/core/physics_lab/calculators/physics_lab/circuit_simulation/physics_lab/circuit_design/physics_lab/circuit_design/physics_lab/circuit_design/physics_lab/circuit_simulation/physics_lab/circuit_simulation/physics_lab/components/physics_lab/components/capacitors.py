"""ATLAS Physics Lab - Capacitors (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Capacitor:
    name: str
    capacitance_farads: float
    voltage_rating: float

    def calculate_charge(self, voltage: float) -> float:
        # Q = C * V
        if voltage > self.voltage_rating:
            raise ValueError(f"WARNING: Voltage {voltage}V exceeds rating {self.voltage_rating}V!")
        return round(self.capacitance_farads * voltage, 8)

def self_test() -> bool:
    c = Capacitor("C1", 0.0001, 16.0) # 100uF, 16V
    assert c.calculate_charge(10.0) == 0.001
    try:
        c.calculate_charge(20.0)
        assert False
    except ValueError:
        pass
    print("capacitors: OK")
    return True

if __name__ == "__main__": self_test()
