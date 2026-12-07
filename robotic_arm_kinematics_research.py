"""DESI Infinity System - Robotic Arm Kinematics Research (v6.2.0)."""
from __future__ import annotations
import logging
import math
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Point2D:
    x: float
    y: float

class ArmKinematics:
    @staticmethod
    def calculate_2d_forward_kinematics(link1_len: float, link2_len: float, theta1_deg: float, theta2_deg: float) -> Point2D:
        """Calculates the X,Y position of the end effector given two joint angles."""
        if link1_len <= 0 or link2_len <= 0:
            raise ValueError("Link lengths must be > 0")
            
        t1 = math.radians(theta1_deg)
        t2 = math.radians(theta2_deg)
        
        x = link1_len * math.cos(t1) + link2_len * math.cos(t1 + t2)
        y = link1_len * math.sin(t1) + link2_len * math.sin(t1 + t2)
        
        return Point2D(round(x, 4), round(y, 4))

def self_test() -> bool:
    kin = ArmKinematics()
    
    # 90 degrees straight up: x=0, y= link1+link2
    p1 = kin.calculate_2d_forward_kinematics(10.0, 10.0, 90.0, 0.0)
    assert p1.x == 0.0 and p1.y == 20.0
    
    # 0 degrees straight right: x= link1+link2, y=0
    p2 = kin.calculate_2d_forward_kinematics(10.0, 10.0, 0.0, 0.0)
    assert p2.x == 20.0 and p2.y == 0.0
    
    print("robotic_arm_kinematics_research: OK")
    return True

if __name__ == "__main__":
    self_test()
