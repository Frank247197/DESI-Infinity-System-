"""ATLAS Career - Engineering Design Capstone (v6.2.0).

Replaces the scientific paper for engineering students. They must submit 
a functional design and a stress analysis report.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class BridgeSpec:
    required_load_tons: float
    max_cost_usd: float

@dataclass
class EngineeringDesign:
    material_chosen: str
    calculated_load_capacity: float
    estimated_cost_usd: float

class EngineeringCapstone:
    def evaluate_design(self, spec: BridgeSpec, design: EngineeringDesign) -> str:
        if design.calculated_load_capacity < spec.required_load_tons:
            return f"FAILED: Bridge collapsed. Load capacity {design.calculated_load_capacity} tons is below required {spec.required_load_tons} tons."
            
        if design.estimated_cost_usd > spec.max_cost_usd:
            return f"FAILED: Over budget by ${design.estimated_cost_usd - spec.max_cost_usd}."
            
        return f"PASSED: Design is structurally sound and within budget using {design.material_chosen}."

def self_test() -> bool:
    capstone = EngineeringCapstone()
    spec = BridgeSpec(100.0, 50000.0)
    
    # Good Engineer
    good_design = EngineeringDesign("Reinforced Concrete", 120.0, 45000.0)
    assert "PASSED" in capstone.evaluate_design(spec, good_design)
    
    # Bad Engineer
    bad_design = EngineeringDesign("Wood", 10.0, 2000.0)
    assert "FAILED: Bridge collapsed" in capstone.evaluate_design(spec, bad_design)
    print("engineering_design_capstone: OK")
    return True

if __name__ == "__main__": self_test()
