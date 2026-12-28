
"""
DESI∞ ROBOTICS SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict
from math import cos, sin, radians, sqrt


@dataclass
class RoboticsResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class RoboticsSimulationEngine:

    def __init__(self):
        self.name = "DESI Robotics Simulation Engine"

    def calculate_joint_position(
        self, arm_length, angle_degrees
    ):

        if arm_length < 0:
            raise ValueError("Arm length cannot be negative.")

        angle = radians(angle_degrees)

        x = arm_length * cos(angle)
        y = arm_length * sin(angle)

        return RoboticsResult(
            self.name,
            "Single Joint Position",
            {
                "x": x,
                "y": y,
                "angle": angle_degrees
            },
            {
                "x": "m",
                "y": "m",
                "angle": "degrees"
            }
        )

    def two_link_forward_kinematics(
        self, length_1, length_2, angle_1, angle_2
    ):

        if length_1 < 0 or length_2 < 0:
            raise ValueError("Link lengths cannot be negative.")

        a1 = radians(angle_1)
        a2 = radians(angle_2)

        x = (
            length_1 * cos(a1)
            + length_2 * cos(a1 + a2)
        )

        y = (
            length_1 * sin(a1)
            + length_2 * sin(a1 + a2)
        )

        return RoboticsResult(
            self.name,
            "Two-Link Forward Kinematics",
            {
                "x": x,
                "y": y,
                "end_effector_distance": sqrt(x*x + y*y)
            },
            {"position": "m"}
        )

    def calculate_robot_speed(self, distance, time):

        if distance < 0 or time <= 0:
            raise ValueError("Invalid movement parameters.")

        speed = distance / time

        return RoboticsResult(
            self.name,
            "Robot Movement Speed",
            {"distance": distance, "time": time, "speed": speed},
            {"distance": "m", "time": "s", "speed": "m/s"}
        )


if __name__ == "__main__":

    engine = RoboticsSimulationEngine()

    print(
        engine.two_link_forward_kinematics(
            2, 1, 30, 45
        ).to_dict()
    )
