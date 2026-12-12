"""ATLAS Physics Lab - Wire Connection Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import List, Tuple
VERSION = "6.2.0"

class WiringEngine:
    def __init__(self) -> None:
        self.connections: List[Tuple[str, str]] = []

    def connect(self, pin_a: str, pin_b: str) -> str:
        if pin_a == pin_b:
            return "ERROR: Cannot short a pin to itself."
        if (pin_a, pin_b) in self.connections or (pin_b, pin_a) in self.connections:
            return "WARNING: Wire already exists."
            
        self.connections.append((pin_a, pin_b))
        return f"CONNECTED: {pin_a} -> {pin_b}."

def self_test() -> bool:
    engine = WiringEngine()
    assert "CONNECTED" in engine.connect("R1_Pin2", "LED_Anode")
    assert "WARNING" in engine.connect("LED_Anode", "R1_Pin2")
    print("wire_connection_engine: OK")
    return True

if __name__ == "__main__": self_test()
