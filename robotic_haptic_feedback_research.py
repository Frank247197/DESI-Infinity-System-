"""DESI Infinity System - Robotic Haptic Feedback Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class HapticSignal:
    tissue_density: float # 0.0 (soft) to 1.0 (bone)
    resistance_force: float
    
class HapticFeedbackEngine:
    def __init__(self, max_motor_output: float = 10.0) -> None:
        self.max_motor = max_motor_output

    def calculate_surgeon_feedback(self, signal: HapticSignal) -> float:
        """Maps tissue density to physical resistance on the surgeon's controller."""
        if not (0.0 <= signal.tissue_density <= 1.0):
            raise ValueError("Density must be 0.0 to 1.0")
        
        # Linear mapping: soft tissue = low feedback, bone = max feedback
        feedback = signal.tissue_density * self.max_motor
        return round(min(feedback, self.max_motor), 2)

def self_test() -> bool:
    engine = HapticFeedbackEngine(max_motor_output=10.0)
    
    assert engine.calculate_surgeon_feedback(HapticSignal(0.0, 0.0)) == 0.0 # Air/Soft
    assert engine.calculate_surgeon_feedback(HapticSignal(1.0, 0.0)) == 10.0 # Bone
    
    try:
        engine.calculate_surgeon_feedback(HapticSignal(1.5, 0.0))
        raise AssertionError("Expected validation error")
    except ValueError:
        pass
    print("robotic_haptic_feedback_research: OK")
    return True

if __name__ == "__main__":
    self_test()
