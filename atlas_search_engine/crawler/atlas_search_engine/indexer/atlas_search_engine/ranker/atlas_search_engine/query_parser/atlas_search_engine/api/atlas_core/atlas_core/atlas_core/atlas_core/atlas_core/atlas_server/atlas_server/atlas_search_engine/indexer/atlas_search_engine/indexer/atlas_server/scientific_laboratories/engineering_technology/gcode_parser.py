"""ATLAS Engineering Lab - G-Code Parser (v6.2.0).

Reads raw G-code and extracts the coordinates, commands, and feed rates.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class GCodeCommand:
    command: str # e.g., "G1", "M104"
    params: Dict[str, float] # e.g., {"X": 10.0, "Y": 20.0, "F": 1200.0}

class GCodeParser:
    def parse_line(self, line: str) -> GCodeCommand:
        """Parses a single line of G-code."""
        line = line.strip().upper()
        if not line or line.startswith(";"):
            return None
            
        parts = line.split()
        command = parts[0]
        params = {}
        
        for part in parts[1:]:
            if len(part) > 1 and part[0].isalpha():
                key = part[0]
                try:
                    val = float(part[1:])
                    params[key] = val
                except ValueError:
                    pass # Ignore comments or invalid params
                    
        return GCodeCommand(command, params)

    def parse_file(self, gcode_text: str) -> List[GCodeCommand]:
        commands = []
        for line in gcode_text.splitlines():
            cmd = self.parse_line(line)
            if cmd:
                commands.append(cmd)
        return commands

def self_test() -> bool:
    parser = GCodeParser()
    code = "G1 X10.5 Y20.0 F1200\nM104 S200\n; This is a comment"
    commands = parser.parse_file(code)
    
    assert len(commands) == 2
    assert commands[0].command == "G1"
    assert commands[0].params["X"] == 10.5
    assert commands[1].command == "M104"
    assert commands[1].params["S"] == 200.0
    print("gcode_parser: OK")
    return True

if __name__ == "__main__": self_test()
