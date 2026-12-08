"""DESI Infinity System - Virtual Reality Surgery Simulator (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class VRTrainingSession:
    task_time_sec: float
    error_count: int

    def calculate_score(self) -> str:
        if self.error_count > 5:
            return "FAIL: Too many errors. Repeat module."
        if self.task_time_sec < 120 and self.error_count <= 1:
            return "EXCELLENT: Proficient skill demonstrated."
        return "PASS: Competent but requires speed improvement."

def self_test() -> bool:
    assert "FAIL" in VRTrainingSession(100, 6).calculate_score()
    assert "EXCELLENT" in VRTrainingSession(90, 0).calculate_score()
    print("virtual_reality_surgery_simulator: OK")
    return True

if __name__ == "__main__": self_test()
