"""DESI Infinity System - Joint Anatomy Database (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List

VERSION = "6.2.0"

@dataclass
class Joint:
    name: str
    joint_type: str # e.g., Hinge, Ball-and-socket
    is_weight_bearing: bool

class JointAnatomyDB:
    def __init__(self) -> None:
        self._joints: Dict[str, Joint] = {}

    def add_joint(self, joint: Joint) -> None:
        self._joints[joint.name.lower()] = joint

    def get_weight_bearing(self) -> List[Joint]:
        return [j for j in self._joints.values() if j.is_weight_bearing]

def self_test() -> bool:
    db = JointAnatomyDB()
    db.add_joint(Joint("Knee", "Hinge", True))
    db.add_joint(Joint("Shoulder", "Ball-and-socket", False))
    assert len(db.get_weight_bearing()) == 1
    print("joint_anatomy_database: OK")
    return True

if __name__ == "__main__": self_test()
