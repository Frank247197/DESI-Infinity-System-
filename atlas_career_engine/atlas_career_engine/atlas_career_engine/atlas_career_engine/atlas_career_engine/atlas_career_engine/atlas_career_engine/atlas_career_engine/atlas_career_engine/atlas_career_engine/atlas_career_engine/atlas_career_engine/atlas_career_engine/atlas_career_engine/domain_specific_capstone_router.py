"""ATLAS Career - Domain Specific Capstone Router (v6.2.0).

Routes the final brutal exam to the correct profession.
"""
from dataclasses import dataclass
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class CapstoneRequest:
    candidate_id: str
    domain: str # "medical", "law", "engineering", "phd_science"

class CapstoneRouter:
    def route_to_exam(self, request: CapstoneRequest) -> str:
        domain = request.domain.lower()
        
        if domain == "medical":
            return "ROUTING: Medical Clinical Capstone (Virtual Patient Diagnosis)."
        elif domain == "law":
            return "ROUTING: Law Legal Capstone (Drafting Legal Brief)."
        elif domain == "engineering":
            return "ROUTING: Engineering Design Capstone (Stress Analysis)."
        elif domain == "phd_science" or domain == "phd":
            return "ROUTING: PhD Paper Publishing Exam (Scientific Journal Submission)."
            
        return "ERROR: No capstone exam exists for this domain."

def self_test() -> bool:
    router = CapstoneRouter()
    assert "Medical" in router.route_to_exam(CapstoneRequest("C1", "medical"))
    assert "Legal" in router.route_to_exam(CapstoneRequest("C2", "law"))
    assert "Scientific" in router.route_to_exam(CapstoneRequest("C3", "phd_science"))
    print("domain_specific_capstone_router: OK")
    return True

if __name__ == "__main__": self_test()
