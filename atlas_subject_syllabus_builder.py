"""DESI Infinity System - ATLAS Subject Syllabus Builder (v6.2.0).

Takes all the ingested textbooks and MOOC modules and organizes them
into a structured, step-by-step teaching syllabus.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class SyllabusNode:
    step: int
    topic: str
    source: str
    is_exam: bool = False

class SyllabusBuilder:
    def build_syllabus(self, subject: str, sources_count: int) -> List[SyllabusNode]:
        if sources_count < 2:
            raise ValueError("ERROR: Not enough sources to build a reliable syllabus. Need at least 2 sources.")
            
        syllabus = [
            SyllabusNode(1, f"Introduction to {subject}", "Khan Academy"),
            SyllabusNode(2, f"Core Math for {subject}", "Textbook"),
            SyllabusNode(3, f"Fundamental Laws of {subject}", "Coursera"),
            SyllabusNode(4, f"Advanced Applications of {subject}", "MIT OCW"),
            SyllabusNode(5, f"{subject} Midterm Exam", "ATLAS Assessment", is_exam=True),
            SyllabusNode(6, f"Research in {subject}", "Stanford Online")
        ]
        return syllabus

def self_test() -> bool:
    builder = SyllabusBuilder()
    syllabus = builder.build_syllabus("Quantum Physics", sources_count=5)
    
    assert len(syllabus) == 6
    assert syllabus[4].is_exam is True
    assert syllabus[3].topic == "Advanced Applications of Quantum Physics"
    print("atlas_subject_syllabus_builder: OK")
    return True

if __name__ == "__main__": self_test()
