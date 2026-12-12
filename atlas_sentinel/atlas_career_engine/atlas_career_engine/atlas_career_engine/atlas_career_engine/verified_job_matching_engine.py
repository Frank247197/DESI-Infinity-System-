"""ATLAS Career - Verified Job Matching Engine (v6.2.0).

Only matches candidates to jobs IF they have passed the 12 ATLAS tests.
"""
from dataclasses import dataclass
from typing import List
from atlas_career_engine.candidate_assessment_engine import Candidate
VERSION = "6.2.0"

@dataclass
class JobListing:
    job_id: str
    company_name: str
    title: str
    required_skills: List[str]

class VerifiedJobMatcher:
    def __init__(self, jobs: List[JobListing]) -> None:
        self.jobs = jobs

    def match_candidate_to_job(self, candidate: Candidate) -> str:
        # The Ultimate Guardrail: If they aren't certified, they cannot be matched.
        if not candidate.is_certified:
            return f"REJECTED: {candidate.name} is not ATLAS-certified. Cannot link to any company."
            
        matches = []
        skills_lower = [s.lower() for s in candidate.claimed_skills]
        
        for job in self.jobs:
            req_lower = [s.lower() for s in job.required_skills]
            match_count = sum(1 for req in req_lower if req in skills_lower)
            
            if match_count >= (len(job.required_skills) / 2):
                matches.append(job)
                
        if not matches:
            return f"NO MATCH: {candidate.name} is certified but no open jobs match their skills."
            
        job = matches[0]
        return f"SUCCESS: ATLAS verified {candidate.name} and linked them to '{job.title}' at {job.company_name}."

def self_test() -> bool:
    jobs = [JobListing("J1", "Google", "AI Engineer", ["Python", "AI"])]
    matcher = VerifiedJobMatcher(jobs)
    
    # Uncertified candidate
    uncertified = Candidate("C1", "John", ["Python", "AI"], is_certified=False)
    assert "REJECTED" in matcher.match_candidate_to_job(uncertified)
    
    # Certified candidate
    certified = Candidate("C2", "Franklin", ["Python", "AI"], is_certified=True)
    assert "SUCCESS" in matcher.match_candidate_to_job(certified)
    assert "Google" in matcher.match_candidate_to_job(certified)
    
    print("verified_job_matching_engine: OK")
    return True

if __name__ == "__main__": self_test()
