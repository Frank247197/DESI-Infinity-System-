"""ATLAS Career - Non-Academic Certification (v6.2.0).

Certifies self-taught individuals (Hyper-Skilled) based on practical tests.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PracticalCandidate:
    candidate_id: str
    name: str
    skill_domain: str
    portfolio_score: float = 0.0
    sandbox_test_passed: bool = False
    is_certified: bool = False

class NonAcademicEngine:
    def certify_candidate(self, candidate: PracticalCandidate) -> str:
        # Must have a strong portfolio OR pass the practical sandbox
        if candidate.portfolio_score >= 85.0 and candidate.sandbox_test_passed:
            candidate.is_certified = True
            return f"HYPER-SKILLED CERTIFIED: {candidate.name} is verified in {candidate.skill_domain}."
            
        return f"FAILED: {candidate.name} did not meet the practical skill thresholds."

def self_test() -> bool:
    engine = NonAcademicEngine()
    
    # Self-taught genius
    genius = PracticalCandidate("C1", "Alex", "Full-Stack Development", portfolio_score=95.0, sandbox_test_passed=True)
    assert "HYPER-SKILLED" in engine.certify_candidate(genius)
    print("non_academic_certification: OK")
    return True

if __name__ == "__main__": self_test()
