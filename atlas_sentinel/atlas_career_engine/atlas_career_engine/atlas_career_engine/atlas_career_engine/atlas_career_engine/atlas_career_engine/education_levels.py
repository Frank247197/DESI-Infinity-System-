"""ATLAS Career - Education Levels (v6.2.0).

Defines the strict educational tiers to prevent mismatched testing.
"""
from enum import Enum
VERSION = "6.2.0"

class EducationLevel(Enum):
    HIGH_SCHOOL = 1
    UNDERGRADUATE = 2
    MASTERS = 3
    PHD = 4

    @staticmethod
    def get_description(level: "EducationLevel") -> str:
        descriptions = {
            EducationLevel.HIGH_SCHOOL: "Basic Sciences, Algebra, History, Literature",
            EducationLevel.UNDERGRADUATE: "Calculus, Organic Chemistry, Programming",
            EducationLevel.MASTERS: "Advanced Research Methods, Specialized Domain Theory",
            EducationLevel.PHD: "Novel Research, Advanced Mathematics, Peer-Review Standards"
        }
        return descriptions.get(level, "Unknown Level")

def self_test() -> bool:
    assert EducationLevel.HIGH_SCHOOL.value == 1
    assert "Algebra" in EducationLevel.get_description(EducationLevel.HIGH_SCHOOL)
    assert "Novel Research" in EducationLevel.get_description(EducationLevel.PHD)
    print("education_levels: OK")
    return True

if __name__ == "__main__": self_test()
