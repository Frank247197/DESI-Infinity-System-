"""DESI Infinity System - Surgical Robot Safety Monitor (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SafetyLimits:
    max_velocity_mm_s: float
    max_force_newtons: float
    workspace_radius_mm: float

class SafetyMonitor:
    def __init__(self, limits: SafetyLimits) -> None:
        if limits.max_velocity_mm_s <= 0 or limits.max_force_newtons <= 0:
            raise ValueError("Safety limits must be positive")
        self.limits = limits

    def validate_movement(self, current_velocity: float, current_force: float, target_x: float, target_y: float) -> bool:
        """Instantly halts if the robot exceeds velocity, force, or workspace bounds."""
        if current_velocity > self.limits.max_velocity_mm_s:
            raise RuntimeError(f"HAZARD: Velocity {current_velocity} exceeds {self.limits.max_velocity_mm_s}")
        if current_force > self.limits.max_force_newtons:
            raise RuntimeError(f"HAZARD: Force {current_force}N exceeds {self.limits.max_force_newtons}N")
        
        distance = (target_x**2 + target_y**2)**0.5
        if distance > self.limits.workspace_radius_mm:
            raise RuntimeError(f"HAZARD: Target outside workspace radius")
        return True

def self_test() -> bool:
    monitor = SafetyMonitor(SafetyLimits(max_velocity_mm_s=50.0, max_force_newtons=10.0, workspace_radius_mm=200.0))
    
    assert monitor.validate_movement(40.0, 5.0, 100.0, 100.0) is True
    
    try:
        monitor.validate_movement(60.0, 5.0, 100.0, 100.0)
        raise AssertionError("Expected velocity hazard")
    except RuntimeError:
        pass
        
    print("surgical_robot_safety_monitor: OK")
    return True

if __name__ == "__main__":
    self_test()
