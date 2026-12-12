"""ATLAS Physics Lab - Breadboard Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

class Breadboard:
    def __init__(self, rows: int = 30, columns: int = 10) -> None:
        self.rows = rows
        self.columns = columns
        self.grid: Dict[str, str] = {}

    def place_component(self, component_id: str, row: int, col: int) -> str:
        if not (1 <= row <= self.rows and 1 <= col <= self.columns):
            return "ERROR: Out of bounds."
            
        pos = f"{row}-{col}"
        if pos in self.grid:
            return f"COLLISION: Slot {pos} is occupied by {self.grid[pos]}."
            
        self.grid[pos] = component_id
        return f"PLACED: {component_id} at {pos}."

def self_test() -> bool:
    bb = Breadboard()
    assert "PLACED" in bb.place_component("R1", 5, 3)
    assert "COLLISION" in bb.place_component("R2", 5, 3)
    print("breadboard_engine: OK")
    return True

if __name__ == "__main__": self_test()
