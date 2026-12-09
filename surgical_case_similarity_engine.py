"""DESI Infinity System - Surgical Case Similarity Engine (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CaseFeatures:
    age: int
    bmi: float
    has_diabetes: bool

    def calculate_similarity(self, other: "CaseFeatures") -> float:
        score = 0.0
        if abs(self.age - other.age) <= 5: score += 0.4
        if abs(self.bmi - other.bmi) <= 2.0: score += 0.3
        if self.has_diabetes == other.has_diabetes: score += 0.3
        return round(score, 2)

def self_test() -> bool:
    c1 = CaseFeatures(45, 25.0, False)
    c2 = CaseFeatures(46, 26.0, False)
    assert c1.calculate_similarity(c2) == 1.0
    print("surgical_case_similarity_engine: OK")
    return True

if __name__ == "__main__": self_test()
