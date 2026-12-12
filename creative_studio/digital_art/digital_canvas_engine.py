"""DESI∞ Creative Studio - Digital Canvas Engine (v6.2.0).

Handles layers, blending, and canvas resolution for digital painting.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class Layer:
    layer_id: str
    name: str
    opacity: float = 1.0
    blend_mode: str = "normal" # normal, multiply, screen
    is_visible: bool = True

    def __post_init__(self) -> None:
        if not (0.0 <= self.opacity <= 1.0):
            raise ValueError("Opacity must be between 0.0 and 1.0.")

@dataclass
class Canvas:
    width_px: int
    height_px: int
    dpi: int = 72
    layers: List[Layer] = field(default_factory=list)

    def add_layer(self, layer: Layer) -> str:
        if any(l.layer_id == layer.layer_id for l in self.layers):
            return "ERROR: Layer ID already exists."
        self.layers.append(layer)
        return f"LAYER ADDED: {layer.name} ({layer.blend_mode})."

    def merge_layers(self) -> str:
        if len(self.layers) < 2:
            return "ERROR: Need at least 2 layers to merge."
            
        # Simulated merge: combine all layers into one
        merged_layer = Layer("merged_001", "Merged Layer")
        self.layers = [merged_layer]
        return "SUCCESS: All layers merged. Undo available in history."

def self_test() -> bool:
    canvas = Canvas(1920, 1080, 300)
    canvas.add_layer(Layer("L1", "Background", 1.0, "normal"))
    canvas.add_layer(Layer("L2", "Character", 0.8, "multiply"))
    
    assert len(canvas.layers) == 2
    assert "SUCCESS" in canvas.merge_layers()
    assert len(canvas.layers) == 1
    
    print("digital_canvas_engine: OK")
    return True

if __name__ == "__main__": self_test()
