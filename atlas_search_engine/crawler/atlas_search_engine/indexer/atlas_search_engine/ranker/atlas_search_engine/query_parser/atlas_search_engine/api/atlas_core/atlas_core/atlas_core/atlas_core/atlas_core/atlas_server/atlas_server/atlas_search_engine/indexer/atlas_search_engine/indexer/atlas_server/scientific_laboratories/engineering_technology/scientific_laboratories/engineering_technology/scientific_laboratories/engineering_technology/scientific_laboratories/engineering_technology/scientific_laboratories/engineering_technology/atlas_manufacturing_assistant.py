"""ATLAS Engineering Lab - Manufacturing Assistant (v6.2.0).

The AI bridge that allows students to talk to the machine in plain English.
"""
from typing import List
from scientific_laboratories.engineering_technology.gcode_parser import GCodeParser
from scientific_laboratories.engineering_technology.gcode_translator import GCodeTranslator
from scientific_laboratories.engineering_technology.gcode_simulator import GCodeSimulator
VERSION = "6.2.0"

class ManufacturingAssistant:
    def __init__(self) -> None:
        self.parser = GCodeParser()
        self.translator = GCodeTranslator()
        self.simulator = GCodeSimulator()

    def analyze_gcode_for_student(self, gcode_text: str) -> str:
        commands = self.parser.parse_file(gcode_text)
        
        # 1. Simulate for safety
        sim_result = self.simulator.simulate_path(commands)
        if "CRASH" in sim_result:
            return f"WARNING: Do not run this code. {sim_result}"
            
        # 2. Translate for understanding
        translation = self.translator.translate_script(commands[:3]) # Show first 3 lines
        return f"G-CODE IS SAFE. Here is what the first few lines do:\n{translation}"

def self_test() -> bool:
    assistant = ManufacturingAssistant()
    
    safe_code = "G1 X10 Y10 F1200\nG1 X20 Y20"
    result = assistant.analyze_gcode_for_student(safe_code)
    assert "G-CODE IS SAFE" in result
    assert "Linear cut/move" in result
    print("atlas_manufacturing_assistant: OK")
    return True

if __name__ == "__main__": self_test()
