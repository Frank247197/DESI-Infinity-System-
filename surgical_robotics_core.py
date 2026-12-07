"""DESI Infinity System - Surgical Robotics Core (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List, Tuple

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class RobotJoint:
    joint_id: str
    min_angle: float
    max_angle: float
    current_angle: float = 0.0

    def __post_init__(self) -> None:
        if self.current_angle < self.min_angle or self.current_angle > self.max_angle:
            raise ValueError(f"Joint {self.joint_id} initial angle out of bounds")

class SurgicalRobotCore:
    def __init__(self) -> None:
        self._joints: Dict[str, RobotJoint] = {}
        self._is_emergency_stopped: bool = False

    def add_joint(self, joint: RobotJoint) -> None:
        if joint.joint_id in self._joints:
            raise ValueError(f"duplicate joint_id: {joint.joint_id}")
        self._joints[joint.joint_id] = joint

    def move_joint(self, joint_id: str, target_angle: float) -> None:
        if self._is_emergency_stopped:
            raise RuntimeError("Cannot move: EMERGENCY STOP ACTIVE")
        if joint_id not in self._joints:
            raise ValueError("Joint not found")
            
        joint = self._joints[joint_id]
        if not (joint.min_angle <= target_angle <= joint.max_angle):
            raise ValueError(f"Target angle {target_angle} out of safe bounds [{joint.min_angle}, {joint.max_angle}]")
            
        joint.current_angle = target_angle

    def trigger_emergency_stop(self) -> None:
        self._is_emergency_stopped = True

    def reset_emergency_stop(self, authorized: bool) -> None:
        if not authorized:
            raise PermissionError("Unauthorized reset attempt")
        self._is_emergency_stopped = False

def self_test() -> bool:
    robot = SurgicalRobotCore()
    robot.add_joint(RobotJoint("J1", -90.0, 90.0))
    
    robot.move_joint("J1", 45.0)
    assert robot._joints["J1"].current_angle == 45.0
    
    try:
        robot.move_joint("J1", 100.0)
        raise AssertionError("Expected out of bounds error")
    except ValueError:
        pass
        
    robot.trigger_emergency_stop()
    try:
        robot.move_joint("J1", 0.0)
        raise AssertionError("Expected emergency stop error")
    except RuntimeError:
        pass
        
    robot.reset_emergency_stop(authorized=True)
    robot.move_joint("J1", 0.0)
    print("surgical_robotics_core: OK")
    return True

if __name__ == "__main__":
    self_test()
