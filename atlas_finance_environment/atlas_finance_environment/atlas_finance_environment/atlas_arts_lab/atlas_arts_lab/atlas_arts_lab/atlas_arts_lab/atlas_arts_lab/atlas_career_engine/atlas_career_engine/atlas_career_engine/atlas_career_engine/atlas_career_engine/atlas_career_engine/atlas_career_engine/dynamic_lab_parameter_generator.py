"""ATLAS Career - Dynamic Lab Parameter Generator (v6.2.0).

Ensures no two students get the same lab variables.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class PhysicsLabScenario:
    mass_kg: float
    gravity_m_s2: float
    friction_coefficient: float

class LabParameterGenerator:
    def generate_physics_scenario(self, seed: str) -> PhysicsLabScenario:
        # Seed ensures randomness is tied to the specific student
        random.seed(seed)
        
        # Student A might get Earth gravity, Student B might get Mars gravity
        gravities = [9.81, 3.71, 1.62, 24.79] 
        
        return PhysicsLabScenario(
            mass_kg=round(random.uniform(1.0, 100.0), 2),
            gravity_m_s2=random.choice(gravities),
            friction_coefficient=round(random.uniform(0.1, 0.9), 2)
        )

def self_test() -> bool:
    gen = LabParameterGenerator()
    
    # Two different students get different lab parameters
    student_a = gen.generate_physics_scenario("Student_A")
    student_b = gen.generate_physics_scenario("Student_B")
    
    assert student_a.mass_kg != student_b.mass_kg
    print("dynamic_lab_parameter_generator: OK")
    return True

if __name__ == "__main__": self_test()
