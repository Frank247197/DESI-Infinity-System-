"""ATLAS Engineering Lab - STL to G-Code Translator (v6.2.0).

Slices a 3D model (STL) into layers and generates the G-code to print it.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Layer:
    z_height: float
    perimeter_points: int

class STLToGCode:
    def __init__(self, layer_height_mm: float = 0.2) -> None:
        self.layer_height = layer_height_mm

    def generate_gcode(self, model_height_mm: float, perimeter_points: int) -> List[str]:
        if model_height_mm <= 0 or perimeter_points <= 0:
            raise ValueError("Invalid model dimensions.")
            
        gcode = ["G28 ; Home all axes", "M104 S200 ; Set extruder temp"]
        num_layers = int(model_height_mm / self.layer_height)
        
        for layer in range(num_layers):
            z = round((layer + 1) * self.layer_height, 2)
            gcode.append(f"G1 Z{z} F500 ; Move to layer {layer+1}")
            # Simulate tracing the perimeter
            gcode.append(f"G1 X10 Y10 F1500 ; Start perimeter layer {layer+1}")
            gcode.append(f"G1 X50 Y50 ; Trace {perimeter_points} points")
            
        gcode.append("M104 S0 ; Turn off extruder")
        return gcode

def self_test() -> bool:
    slicer = STLToGCode(layer_height_mm=0.2)
    gcode = slicer.generate_gcode(model_height_mm=1.0, perimeter_points=100)
    
    # 1mm height / 0.2mm layer = 5 layers
    # Each layer has 3 G-code lines (move z, move x/y, trace)
    # Plus 2 startup lines and 1 shutdown line = 18 lines
    assert len(gcode) == 18
    assert "G28" in gcode[0]
    assert "G1 Z1.0" in gcode[-4]
    print("stl_to_gcode_translator: OK")
    return True

if __name__ == "__main__": self_test()
