"""DESI Infinity System - ATLAS Job Search Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class JobListing:
    job_id: str
    title: str
    required_skill: str
    is_remote: bool

class JobSearchEngine:
    def __init__(self) -> None:
        self.jobs: List[JobListing] = []

    def add_job(self, job: JobListing) -> None:
        self.jobs.append(job)

    def find_matching_jobs(self, user_skill: str) -> List[JobListing]:
        matches = [j for j in self.jobs if user_skill.lower() in j.required_skill.lower()]
        return matches

def self_test() -> bool:
    engine = JobSearchEngine()
    engine.add_job(JobListing("J1", "Python Developer", "Python", True))
    engine.add_job(JobListing("J2", "Surgeon", "Medicine", False))
    
    matches = engine.find_matching_jobs("Python")
    assert len(matches) == 1
    assert matches[0].title == "Python Developer"
    print("atlas_job_search_engine: OK")
    return True

if __name__ == "__main__": self_test()
