"""ATLAS Physics Lab - Virtual Multimeter (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

class VirtualMultimeter:
    def __init__(self) -> None:
        self.mode = "VOLTAGE" # VOLTAGE, CURRENT, RESISTANCE

    def set_mode(self, mode: str) -> str:
        valid_modes = ["VOLTAGE", "CURRENT", "RESISTANCE"]
        if mode not in valid_modes:
            return "ERROR: Invalid mode."
        self.mode = mode
        return f"MODE SET: {mode}"

    def measure(self, value: float) -> str:
        if self.mode == "VOLTAGE":
            return f"READING: {value} V"
        elif self.mode == "CURRENT":
            return f"READING: {value} A"
        else:
            return f"READING: {value} Ohms"

def self_test() -> bool:
    dmm = VirtualMultimeter()
    assert "MODE SET: CURRENT" in dmm.set_mode("CURRENT")
    assert "READING: 5.0 A" in dmm.measure(5.0)
    print("virtual_multimeter: OK")
    return True

if __name__ == "__main__": self_test()
