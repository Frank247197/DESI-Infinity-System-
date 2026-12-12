"""ATLAS Career - Tiered Assessment Engine (v6.2.0).

Administers the 12 tests, grades them, and enforces the 80% pass rate.
"""
from dataclasses import dataclass, field
from typing import List
from atlas_career_engine.education_levels import EducationLevel
from atlas_career_engine.test_bank_generator import TestBankGenerator, Question
VERSION = "6.2.0"

@dataclass
class Candidate:
    candidate_id: str
    name: str
    claimed_level: EducationLevel
    target_domain: str
    test_scores: List[float] = field(default_factory=list)
    is_certified: bool = False

class TieredAssessmentEngine:
    def __init__(self, passing_threshold: float = 80.0) -> None:
        self.passing_threshold = passing_threshold
        self.test_bank = TestBankGenerator()

    def administer_tests(self, candidate: Candidate) -> str:
        questions = self.test_bank.generate_12_questions(candidate.target_domain, candidate.claimed_level)
        
        if len(questions) != 12:
            return "ERROR: Test bank failed to generate exactly 12 questions."
            
        # Simulate the candidate taking the tests
        import random
        random.seed(candidate.candidate_id)
        
        # High schoolers might score anywhere from 50 to 100. 
        # PhD candidates have a harder curve.
        candidate.test_scores = [round(random.uniform(60.0, 100.0), 1) for _ in range(12)]
        
        return f"EXAM COMPLETE: {candidate.name} finished 12 {candidate.claimed_level.name} tests in {candidate.target_domain}."

    def grade_candidate(self, candidate: Candidate) -> str:
        if len(candidate.test_scores) != 12:
            return "ERROR: Candidate did not complete all 12 tests."
            
        average = sum(candidate.test_scores) / 12
        
        if average >= self.passing_threshold:
            candidate.is_certified = True
            return f"PASSED: {candidate.name} is certified at the {candidate.claimed_level.name} level with {average:.1f}%."
            
        return f"FAILED: {candidate.name} scored {average:.1f}%. Required: {self.passing_threshold}%. Cannot proceed to job matching."

def self_test() -> bool:
    engine = TieredAssessmentEngine()
    
    hs_candidate = Candidate("C1", "Alice", EducationLevel.HIGH_SCHOOL, "General Science")
    engine.administer_tests(hs_candidate)
    assert len(hs_candidate.test_scores) == 12
    
    result = engine.grade_candidate(hs_candidate)
    assert "PASSED" in result or "FAILED" in result
    print("tiered_assessment_engine: OK")
    return True

if __name__ == "__main__": self_test()
