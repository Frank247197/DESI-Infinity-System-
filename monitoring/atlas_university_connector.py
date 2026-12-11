"""DESI Infinity System - ATLAS University Connector (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class UniversityCourse:
    university: str
    course_name: str
    syllabus_url: str
    license_type: str

class UniversityConnector:
    def fetch_open_courses(self, university: str, domain: str) -> List[UniversityCourse]:
        # Simulates calling the MIT OCW / Stanford Online API
        if university.lower() == "mit" and domain.lower() == "physics":
            return [
                UniversityCourse("MIT", "8.01 Classical Mechanics", "ocw.mit.edu/8.01", "CC BY-NC-SA"),
                UniversityCourse("MIT", "8.02 Electricity and Magnetism", "ocw.mit.edu/8.02", "CC BY-NC-SA")
            ]
        elif university.lower() == "stanford" and domain.lower() == "computer science":
            return [
                UniversityCourse("Stanford", "CS106A Programming Methodology", "cs106a.stanford.edu", "CC BY")
            ]
        return []

def self_test() -> bool:
    connector = UniversityConnector()
    mit_courses = connector.fetch_open_courses("MIT", "physics")
    assert len(mit_courses) == 2
    assert "Classical Mechanics" in mit_courses[0].course_name
    
    stanford_courses = connector.fetch_open_courses("Stanford", "computer science")
    assert stanford_courses[0].license_type == "CC BY"
    print("atlas_university_connector: OK")
    return True

if __name__ == "__main__": self_test()
