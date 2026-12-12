"""ATLAS Career - Universal Degree Registry (v6.2.0).

Maps every academic field to its 5 required subjects, ensuring math 
is included in all sciences and the 5th subject is the main field.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class DegreeProgram:
    broad_field: str
    subjects: List[str] # Must be exactly 5
    
    @property
    def main_field(self) -> str:
        return self.subjects[-1]

class DegreeRegistry:
    def __init__(self) -> None:
        self.registry: Dict[str, DegreeProgram] = {
            "Physics": DegreeProgram("Science", ["Mathematics", "Classical Mechanics", "Electromagnetism", "Quantum Mechanics", "Astrophysics"]),
            "Chemistry": DegreeProgram("Science", ["Mathematics", "Organic Chemistry", "Inorganic Chemistry", "Physical Chemistry", "Computational Drug Discovery"]),
            "Biology": DegreeProgram("Science", ["Mathematics", "Cell Biology", "Genetics", "Ecology", "Synthetic Biology"]),
            "Computer Science": DegreeProgram("Science", ["Mathematics", "Algorithms", "Operating Systems", "Networking", "Cybersecurity (Hacking)"]),
            "Medicine": DegreeProgram("Medical", ["Biochemistry", "Anatomy", "Pharmacology", "Pathology", "Neurosurgery"]),
            "Engineering": DegreeProgram("Engineering", ["Mathematics", "Thermodynamics", "Materials Science", "Circuits", "Aerospace Engineering"]),
            "Business": DegreeProgram("Business", ["Mathematics", "Microeconomics", "Accounting", "Marketing", "Algorithmic Trading"]),
            "Law": DegreeProgram("Law", ["Logic", "Constitutional Law", "Criminal Law", "International Law", "Corporate Litigation"]),
            "Journalism": DegreeProgram("Arts", ["Ethics", "Media Law", "Investigative Reporting", "Broadcast Media", "War Correspondence"]),
            "Art": DegreeProgram("Arts", ["Art History", "Color Theory", "Anatomy for Artists", "Digital Illustration", "Concept Art (3D)"]),
            "Humanities": DegreeProgram("Arts", ["Logic", "Philosophy", "Political Science", "Sociology", "Bioethics"])
        }

    def get_program(self, field_name: str) -> DegreeProgram:
        if field_name not in self.registry:
            raise ValueError(f"Degree '{field_name}' not found.")
        return self.registry[field_name]

def self_test() -> bool:
    reg = DegreeRegistry()
    physics = reg.get_program("Physics")
    assert len(physics.subjects) == 5
    assert physics.main_field == "Astrophysics"
    assert "Mathematics" in physics.subjects
    
    law = reg.get_program("Law")
    assert law.main_field == "Corporate Litigation"
    print("universal_degree_registry: OK")
    return True

if __name__ == "__main__": self_test()
