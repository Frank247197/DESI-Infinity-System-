"""ATLAS Career - Job Matching Engine (v6.2.0).

Matches the student's skills to real-world job requirements.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class JobListing:
    job_id: str
    title: str
    required_skills: List[str]

class JobMatcher:
    def __init__(self, jobs: List[JobListing]) -> None:
        self.jobs = jobs

    def find_matches(self, student_skills: List[str]) -> List[JobListing]:
        matched_jobs = []
        student_skills_lower = [s.lower() for s in student_skills]
        
        for job in self.jobs:
            match_count = 0
            for req in job.required_skills:
                if req.lower() in student_skills_lower:
                    match_count += 1
                    
            # Require at least 50% skill match to recommend
            if match_count >= (len(job.required_skills) / 2):
                matched_jobs.append(job)
                
        return matched_jobs

def self_test() -> bool:
    jobs = [
        JobListing("J1", "AI Engineer", ["Python", "PyTorch", "Math"]),
        JobListing("J2", "Web Developer", ["HTML", "CSS", "JavaScript"])
    ]
    matcher = JobMatcher(jobs)
    
    matches = matcher.find_matches(["Python", "PyTorch", "React"])
    assert len(matches) == 1
    assert matches[0].title == "AI Engineer"
    print("job_matching_engine: OK")
    return True

if __name__ == "__main__": self_test()
