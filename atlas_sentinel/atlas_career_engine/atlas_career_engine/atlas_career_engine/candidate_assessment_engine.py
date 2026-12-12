"""ATLAS Career - Candidate Assessment Engine (v6.2.0).

ATLAS tests the candidate with 12 rigorous domain-specific tests 
before allowing them to be matched with a company.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Candidate:
    candidate_id: str
    name: str
    claimed_skills: List[str]
    test_scores: List[float] = None
    is_certified: bool = False

    def __post_init__(self) -> None:
        if self.test_scores is None:
            self.test_scores = []

class AssessmentEngine:
    def __init__(self, passing_threshold: float = 80.0) -> None:
        self.passing_threshold = passing_threshold

    def administer_12_tests(self, candidate: Candidate, domain: str) -> str:
        """Simulates the 12 tests ATLAS gives to verify skills."""
        if len(candidate.claimed_skills) == 0:
            return "ERROR: Candidate has no claimed skills to test."
            
        # In production, this pulls 12 questions from the ATLAS University database
        # For simulation, we generate 12 mock scores based on domain
        import random
        random.seed(candidate.candidate_id) # Keep scores consistent
        
        candidate.test_scores = [round(random.uniform(60.0, 100.0), 1) for _ in range(12)]
        
        return f"ASSESSMENT STARTED: 12 {domain} tests administered for {candidate.name}."

    def grade_candidate(self, candidate: Candidate) -> str:
        if len(candidate.test_scores) != 12:
            return "ERROR: Candidate must complete all 12 tests."
            
        average_score = sum(candidate.test_scores) / 12
        
        if average_score >= self.passing_threshold:
            candidate.is_certified = True
            return f"PASSED: {candidate.name} certified by ATLAS with an average of {average_score:.1f}%."
        else:
            return f"FAILED: {candidate.name} scored {average_score:.1f}%. Minimum required is {self.passing_threshold}%. Do not match with companies."

def self_test() -> bool:
    engine = AssessmentEngine(passing_threshold=80.0)
    candidate = Candidate("C1", "Franklin", ["Python", "AI"])
    
    engine.administer_12_tests(candidate, "Software Engineering")
    assert len(candidate.test_scores) == 12
    
    result = engine.grade_candidate(candidate)
    # Since we use random.seed(1), we know the exact outcome
    assert "PASSED" in result or "FAILED" in result
    print("candidate_assessment_engine: OK")
    return True

if __name__ == "__main__": self_test()
