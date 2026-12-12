"""ATLAS Physics Lab - Schematic Editor (v6.2.0)."""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class SchematicComponent:
    comp_id: str
    comp_type: str
    x: float
    y: float

@dataclass
class Schematic:
    name: str
    components: List[SchematicComponent] = field(default_factory=list)

    def add_component(self, comp: SchematicComponent) -> str:
        if any(c.comp_id == comp.comp_id for c in self.components):
            return "ERROR: Component ID already exists."
        self.components.append(comp)
        return f"ADDED: {comp.comp_type} at ({comp.x}, {comp.y})"

def self_test() -> bool:
    sch = Schematic("Test Circuit")
    assert "ADDED" in sch.add_component(SchematicComponent("R1", "Resistor", 10.0, 20.0))
    assert len(sch.components) == 1
    print("schematic_editor: OK")
    return True

if __name__ == "__main__": self_test()
