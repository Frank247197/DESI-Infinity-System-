"""DESI Infinity System - Robotic Surgical System Architecture (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class RoboticSubsystem:
    name: str
    is_critical: bool
    latency_req_ms: float

class RoboticArchitecture:
    def __init__(self) -> None:
        self._subsystems = {
            "vision": RoboticSubsystem("3D Camera", True, 15.0),
            "arm_control": RoboticSubsystem("Kinematics", True, 1.0),
            "haptics": RoboticSubsystem("Force Feedback", True, 5.0),
            "gui": RoboticSubsystem("Surgeon Console", False, 50.0)
        }

    def validate_latency(self, system_name: str, actual_latency: float) -> str:
        if system_name not in self._subsystems:
            raise ValueError("Unknown subsystem")
        sub = self._subsystems[system_name]
        if sub.is_critical and actual_latency > sub.latency_req_ms:
            return f"CRITICAL FAIL: {system_name} latency {actual_latency}ms exceeds {sub.latency_req_ms}ms."
        return "OK: Latency within bounds."

def self_test() -> bool:
    arch = RoboticArchitecture()
    assert "CRITICAL" in arch.validate_latency("arm_control", 2.0)
    assert "OK" in arch.validate_latency("gui", 60.0)
    print("robotic_surgical_system_architecture: OK")
    return True

if __name__ == "__main__": self_test()
