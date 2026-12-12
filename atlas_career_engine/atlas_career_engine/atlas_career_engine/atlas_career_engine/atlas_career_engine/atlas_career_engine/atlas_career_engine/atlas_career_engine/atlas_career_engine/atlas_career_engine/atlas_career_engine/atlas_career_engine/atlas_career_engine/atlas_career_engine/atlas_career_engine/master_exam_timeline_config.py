"""ATLAS Career - Master Exam Timeline Config (v6.2.0).

The definitive general timeline for all fields.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

class MasterTimeline:
    def __init__(self) -> None:
        self.timeline = {
            "medical": 90,       # 1.5 hours
            "physics": 120,      # 2 hours
            "chemistry": 120,    # 2 hours
            "law": 120,          # 2 hours
            "finance": 90,       # 1.5 hours
            "business": 90,      # 1.5 hours
            "engineering": 150,  # 2.5 hours
            "art": 90,           # 1.5 hours
            "humanities": 90,    # 1.5 hours
            "phd_paper": 240     # 4 hours
        }

    def get_time_limit(self, field: str) -> int:
        return self.timeline.get(field.lower(), 120) # Default 2 hours

def self_test() -> bool:
    timeline = MasterTimeline()
    assert timeline.get_time_limit("medical") == 90
    assert timeline.get_time_limit("phd_paper") == 240
    assert timeline.get_time_limit("unknown") == 120
    print("master_exam_timeline_config: OK")
    return True

if __name__ == "__main__": self_test()
