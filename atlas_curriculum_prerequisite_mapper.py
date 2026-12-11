"""DESI Infinity System - ATLAS Prerequisite Mapper (v6.2.0).

Ensures ATLAS teaches things in the right order. You cannot teach 
Quantum Physics if the student doesn't know Calculus.
"""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

class PrerequisiteMapper:
    def __init__(self) -> None:
        # Maps a complex subject to its required prerequisites
        self.prerequisites: Dict[str, List[str]] = {
            "quantum physics": ["calculus", "linear algebra", "classical mechanics"],
            "machine learning": ["statistics", "python", "linear algebra"],
            "surgery": ["anatomy", "physiology", "pharmacology"]
        }

    def check_readiness(self, target_subject: str, student_knowledge: List[str]) -> str:
        subject = target_subject.lower()
        if subject not in self.prerequisites:
            return f"NO PREREQS FOUND: Ready to teach {target_subject}."
            
        required = set(self.prerequisites[subject])
        known = set([k.lower() for k in student_knowledge])
        
        missing = required - known
        
        if missing:
            return f"PREREQ GAP: Student is missing {list(missing)}. ATLAS will teach these first."
            
        return f"READY: Student has all prerequisites to learn {target_subject}."

def self_test() -> bool:
    mapper = PrerequisiteMapper()
    
    gap = mapper.check_readiness("Quantum Physics", ["Calculus"])
    assert "PREREQ GAP" in gap
    assert "linear algebra" in gap
    
    ready = mapper.check_readiness("Quantum Physics", ["Calculus", "Linear Algebra", "Classical Mechanics"])
    assert "READY" in ready
    print("atlas_curriculum_prerequisite_mapper: OK")
    return True

if __name__ == "__main__": self_test()
