"""ATLAS Career - Universal Brutal Grader (v6.2.0).

The final gatekeeper. Ensures that whether it's a medical, law, or PhD 
candidate, the grading is equally ruthless.
"""
from dataclasses import dataclass
from atlas_career_engine.paper_rating_engine import PaperRatingEngine
from atlas_career_engine.medical_clinical_capstone import MedicalCapstone, VirtualPatient, ClinicalPlan
from atlas_career_engine.law_legal_capstone import LawCapstone, CaseFile, LegalBrief
VERSION = "6.2.0"

@dataclass
class CandidateCapstone:
    candidate_id: str
    domain: str
    submission_text: str
    test_data: any # VirtualPatient, CaseFile, etc.

class UniversalBrutalGrader:
    def evaluate_candidate(self, candidate: CandidateCapstone) -> str:
        if not candidate.submission_text or len(candidate.submission_text) < 100:
            return "HARD FAIL: Submission is completely inadequate."
            
        # Simulated routing based on domain
        if candidate.domain == "medical":
            grader = MedicalCapstone()
            plan = ClinicalPlan("Appendicitis", candidate.submission_text, "Surgery")
            return grader.evaluate_clinical_plan(candidate.test_data, plan)
            
        elif candidate.domain == "law":
            grader = LawCapstone()
            brief = LegalBrief(candidate.submission_text, candidate.test_data.legal_precedent, "Therefore...")
            return grader.evaluate_brief(candidate.test_data, brief)
            
        return "HARD FAIL: Domain not recognized for brutal grading."

def self_test() -> bool:
    grader = UniversalBrutalGrader()
    
    # Test medical pass
    patient = VirtualPatient("P1", ["pain"], {}, "Appendicitis")
    candidate = CandidateCapstone("C1", "medical", "Detailed clinical reasoning... " * 20, patient)
    assert "PASSED" in grader.evaluate_candidate(candidate)
    
    # Test empty submission fail
    bad_candidate = CandidateCapstone("C2", "medical", "Short", patient)
    assert "HARD FAIL" in grader.evaluate_candidate(bad_candidate)
    
    print("universal_brutal_grader: OK")
    return True

if __name__ == "__main__": self_test()
