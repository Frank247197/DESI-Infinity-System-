"""ATLAS Engineering Lab - G-Code Translator (v6.2.0).

Translates raw G-code into natural language so students can understand
what the machine is actually doing.
"""
from typing import List
from scientific_laboratories.engineering_technology.gcode_parser import GCodeCommand
VERSION = "6.2.0"

class GCodeTranslator:
    def translate_command(self, cmd: GCodeCommand) -> str:
        if cmd.command == "G0":
            return f"Rapid move to X:{cmd.params.get('X', 0)} Y:{cmd.params.get('Y', 0)} (No cutting)"
        elif cmd.command == "G1":
            return f"Linear cut/move to X:{cmd.params.get('X', 0)} Y:{cmd.params.get('Y', 0)} at speed {cmd.params.get('F', 0)} mm/min"
        elif cmd.command == "M104":
            return f"Set extruder temperature to {cmd.params.get('S', 0)}°C"
        elif cmd.command == "M140":
            return f"Set bed temperature to {cmd.params.get('S', 0)}°C"
        elif cmd.command == "G28":
            return "Home all axes (Return to origin)"
        return f"Execute {cmd.command} with {cmd.params}"

    def translate_script(self, commands: List[GCodeCommand]) -> str:
        return "\n".join([self.translate_command(c) for c in commands])

def self_test() -> bool:
    translator = GCodeTranslator()
    cmd = GCodeCommand("G1", {"X": 10.0, "Y": 20.0, "F": 1500.0})
    
    result = translator.translate_command(cmd)
    assert "Linear cut/move" in result
    assert "X:10.0" in result
    print("gcode_translator: OK")
    return True

if __name__ == "__main__": self_test()
