"""DESI Infinity System - ATLAS Professor Registry (v6.2.0).

Manages the 50 AI Professors (10 Business, 10 Engineering, 
10 Sciences, 8 Medical, 4 Law, 4 Humanities, 4 Arts).
"""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class AIProfessor:
    prof_id: str
    name: str
    department: str
    specialty: str
    avatar_gender: str

class ProfessorRegistry:
    def __init__(self) -> None:
        self.professors: Dict[str, AIProfessor] = {}

    def register(self, prof: AIProfessor) -> None:
        self.professors[prof.prof_id] = prof

    def get_by_department(self, dept: str) -> list[AIProfessor]:
        return [p for p in self.professors.values() if p.department.lower() == dept.lower()]

def self_test() -> bool:
    registry = ProfessorRegistry()
    registry.register(AIProfessor("P1", "Dr. Ada", "Engineering", "Robotics", "Female"))
    registry.register(AIProfessor("P2", "Prof. Max", "Business", "Finance", "Male"))
    
    assert len(registry.get_by_department("Engineering")) == 1
    assert registry.get_by_department("Engineering")[0].name == "Dr. Ada"
    print("atlas_professor_registry: OK")
    return True

if __name__ == "__main__": self_test()
