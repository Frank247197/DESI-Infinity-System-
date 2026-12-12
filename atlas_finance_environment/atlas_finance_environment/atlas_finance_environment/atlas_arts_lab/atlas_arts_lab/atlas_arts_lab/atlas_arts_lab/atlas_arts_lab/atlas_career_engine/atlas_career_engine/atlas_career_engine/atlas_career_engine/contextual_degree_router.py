"""ATLAS Career - Contextual Degree Router (v6.2.0).

Routes the student to the correct environment based on their 5-subject structure.
"""
from atlas_career_engine.universal_degree_registry import DegreeRegistry, DegreeProgram
VERSION = "6.2.0"

class DegreeRouter:
    def __init__(self) -> None:
        self.registry = DegreeRegistry()

    def route_exam_environment(self, field_name: str) -> str:
        program = self.registry.get_program(field_name)
        main = program.main_field.lower()
        
        if "astrophysics" in main or "quantum" in main:
            return "ROUTING: Orbital Telescope Lab (Space Simulation)."
        elif "drug" in main or "synthetic" in main:
            return "ROUTING: Bioinformatics Lab."
        elif "hacking" in main:
            return "ROUTING: Cybersecurity Cyber-Range."
        elif "neurosurgery" in main:
            return "ROUTING: Virtual Operating Room."
        elif "aerospace" in main:
            return "ROUTING: Flight Simulator & CAD Lab."
        elif "trading" in main:
            return "ROUTING: Wall Street Virtual Terminal."
        elif "litigation" in main:
            return "ROUTING: Supreme Court Virtual Trial."
        elif "war" in main:
            return "ROUTING: War Zone Newsroom Simulator."
        elif "concept art" in main:
            return "ROUTING: Locked 3D Creative Studio."
        elif "bioethics" in main:
            return "ROUTING: Philosophical Debate Arena."
            
        return "ROUTING: General Examination Room."

def self_test() -> bool:
    router = DegreeRouter()
    assert "Telescope" in router.route_exam_environment("Physics")
    assert "Wall Street" in router.route_exam_environment("Business")
    assert "Supreme Court" in router.route_exam_environment("Law")
    print("contextual_degree_router: OK")
    return True

if __name__ == "__main__": self_test()
