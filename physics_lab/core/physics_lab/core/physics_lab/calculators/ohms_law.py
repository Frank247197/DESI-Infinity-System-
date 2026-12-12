"""ATLAS Physics Lab - Ohm's Law Calculator (v6.2.0).

Calculates Voltage (V), Current (I), and Resistance (R).
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class OhmsLaw:
    voltage: float = None
    current: float = None
    resistance: float = None

    def solve(self) -> dict:
        if self.voltage is not None and self.current is not None:
            # R = V / I
            if self.current == 0: raise ZeroDivisionError("Current cannot be zero.")
            self.resistance = round(self.voltage / self.current, 4)
        
        elif self.voltage is not None and self.resistance is not None:
            # I = V / R
            if self.resistance == 0: raise ZeroDivisionError("Resistance cannot be zero.")
            self.current = round(self.voltage / self.resistance, 4)
            
        elif self.current is not None and self.resistance is not None:
            # V = I * R
            self.voltage = round(self.current * self.resistance, 4)
            
        else:
            raise ValueError("Must provide exactly two values to solve for the third.")
            
        return {"Voltage (V)": self.voltage, "Current (A)": self.current, "Resistance (Ohms)": self.resistance}

def self_test() -> bool:
    # Test finding Resistance
    calc1 = OhmsLaw(voltage=12.0, current=2.0)
    assert calc1.solve()["Resistance (Ohms)"] == 6.0
    
    # Test finding Current
    calc2 = OhmsLaw(voltage=12.0, resistance=4.0)
    assert calc2.solve()["Current (A)"] == 3.0
    
    print("ohms_law: OK")
    return True

if __name__ == "__main__": self_test()
