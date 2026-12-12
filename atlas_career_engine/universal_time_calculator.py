"""ATLAS Career - Universal Time Calculator (v6.2.0).

Calculates the strict, non-negotiable time limit for every field.
"""
from dataclasses import dataclass
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class TimeLimit:
    field: str
    total_minutes: int

class TimeCalculator:
    def calculate_limit(self, field: str, level: EducationLevel) -> TimeLimit:
        # Base times for standard exams
        base_times = {
            "physics": 120,
            "chemistry": 120,
            "medical": 90,
            "law": 120,
            "finance": 90,
            "engineering": 150,
            "art": 90,
            "humanities": 90
        }
        
        base = base_times.get(field.lower(), 120)
        
        # PhD candidates get more time for the paper, but the pressure is higher
        if level == EducationLevel.PHD:
            base = 240 # 4 hours for a full scientific paper
            
        # High schoolers get slightly less time to test their speed
        elif level == EducationLevel.HIGH_SCHOOL:
            base = int(base * 0.75)
            
        return TimeLimit(field, base)

def self_test() -> bool:
    calc = TimeCalculator()
    
    assert calc.calculate_limit("medical", EducationLevel.UNDERGRADUATE).total_minutes == 90
    assert calc.calculate_limit("physics", EducationLevel.PHD).total_minutes == 240
    assert calc.calculate_limit("law", EducationLevel.HIGH_SCHOOL).total_minutes == 90 # 120 * 0.75
    print("universal_time_calculator: OK")
    return True

if __name__ == "__main__": self_test()
