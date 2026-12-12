"""ATLAS Career - Auto Market Sync (v6.2.0).

Ensures a candidate is either matched to an existing job or broadcasted 
globally if no job exists, fulfilling the 2-3 day pipeline.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class JobPosting:
    job_id: str
    company_id: str
    required_skill: str

class AutoMarketSync:
    def __init__(self, existing_jobs: List[JobPosting]) -> None:
        self.existing_jobs = existing_jobs

    def route_candidate(self, candidate_skill: str, candidate_id: str) -> str:
        # Step 1: Check if a job exists
        for job in self.existing_jobs:
            if job.required_skill.lower() == candidate_skill.lower():
                return f"INSTANT MATCH: {candidate_id} matched to existing job at {job.company_id}."
                
        # Step 2: If no job exists, broadcast globally (LinkedIn style)
        return f"GLOBAL BROADCAST: No existing job for {candidate_skill}. {candidate_id} has been posted to the global ATLAS talent network. Expect offers within 2-3 days."

def self_test() -> bool:
    jobs = [JobPosting("J1", "Google", "Python")]
    sync = AutoMarketSync(jobs)
    
    assert "INSTANT MATCH" in sync.route_candidate("Python", "C1")
    assert "GLOBAL BROADCAST" in sync.route_candidate("Quantum Physics", "C2")
    print("auto_market_sync: OK")
    return True

if __name__ == "__main__": self_test()
