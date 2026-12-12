"""ATLAS Engineering Lab - G-Code Simulator (v6.2.0).

Simulates the G-code toolpath to detect collisions or out-of-bounds movements
BEFORE the physical machine runs.
"""
from typing import List
from scientific_laboratories.engineering_technology.gcode_parser import GCodeCommand
VERSION = "6.2.0"

class GCodeSimulator:
    def __init__(self, max_x: float = 200.0, max_y: float = 200.0, max_z: float = 200.0) -> None:
        self.max_x = max_x
        self.max_y = max_y
        self.max_z = max_z
        self.current_x = 0.0
        self.current_y = 0.0
        self.current_z = 0.0

    def simulate_path(self, commands: List[GCodeCommand]) -> str:
        for cmd in commands:
            if "X" in cmd.params: self.current_x = cmd.params["X"]
            if "Y" in cmd.params: self.current_y = cmd.params["Y"]
            if "Z" in cmd.params: self.current_z = cmd.params["Z"]
            
            # Collision / Bounds Check
            if self.current_x < 0 or self.current_x > self.max_x:
                return f"CRASH DETECTED: X axis limit exceeded at {self.current_x}."
            if self.current_y < 0 or self.current_y > self.max_y:
                return f"CRASH DETECTED: Y axis limit exceeded at {self.current_y}."
            if self.current_z < 0 or self.current_z > self.max_z:
                return f"CRASH DETECTED: Z axis limit exceeded at {self.current_z}."
                
        return f"SIMULATION SUCCESS: {len(commands)} commands executed safely."

def self_test() -> bool:
    sim = GCodeSimulator(max_x=100.0, max_y=100.0)
    
    # Safe path
    safe_cmds = [GCodeCommand("G1", {"X": 50.0, "Y": 50.0}), GCodeCommand("G1", {"X": 90.0, "Y": 90.0})]
    assert "SUCCESS" in sim.simulate_path(safe_cmds)
    
    # Crashing path
    crash_cmds = [GCodeCommand("G1", {"X": 150.0})]
    assert "CRASH DETECTED" in sim.simulate_path(crash_cmds)
    
    print("gcode_simulator: OK")
    return True

if __name__ == "__main__": self_test()
