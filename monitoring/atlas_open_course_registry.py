"""DESI Infinity System - ATLAS Open Course Registry (v6.2.0)."""
from dataclasses import dataclass, field
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class RegistryEntry:
    university: str
    courses_ingested: List[str] = field(default_factory=list)

class OpenCourseRegistry:
    def __init__(self) -> None:
        self.registry: Dict[str, RegistryEntry] = {}

    def log_ingestion(self, university: str, course_name: str) -> str:
        if university not in self.registry:
            self.registry[university] = RegistryEntry(university)
            
        self.registry[university].courses_ingested.append(course_name)
        return f"LOGGED: {university} - {course_name} has been added to ATLAS knowledge base."

    def get_total_courses(self) -> int:
        return sum(len(entry.courses_ingested) for entry in self.registry.values())

def self_test() -> bool:
    registry = OpenCourseRegistry()
    assert "LOGGED" in registry.log_ingestion("MIT", "8.01 Physics")
    assert "LOGGED" in registry.log_ingestion("Stanford", "CS106A")
    
    assert registry.get_total_courses() == 2
    print("atlas_open_course_registry: OK")
    return True

if __name__ == "__main__": self_test()
