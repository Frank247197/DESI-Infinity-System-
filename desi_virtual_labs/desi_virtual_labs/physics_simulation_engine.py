
"""
DESI∞ PHYSICS SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict
from math import sqrt
from typing import Any


@dataclass
class SimulationResult:
    engine: str
    experiment: str
    values: dict[str, Any]
    units: dict[str, str]
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class PhysicsSimulationEngine:

    def __init__(self):
        self.name = "DESI Physics Simulation Engine"

    def calculate_motion(
        self,
        initial_velocity: float,
        acceleration: float,
        time: float
    ) -> SimulationResult:

        if time < 0:
            raise ValueError("Time cannot be negative.")

        distance = (
            initial_velocity * time
            + 0.5 * acceleration * time ** 2
        )

        final_velocity = (
            initial_velocity + acceleration * time
        )

        return SimulationResult(
            engine=self.name,
            experiment="Linear Motion",
            values={
                "initial_velocity": initial_velocity,
                "acceleration": acceleration,
                "time": time,
                "distance": distance,
                "final_velocity": final_velocity
            },
            units={
                "initial_velocity": "m/s",
                "acceleration": "m/s²",
                "time": "s",
                "distance": "m",
                "final_velocity": "m/s"
            }
        )

    def calculate_force(
        self,
        mass: float,
        acceleration: float
    ) -> SimulationResult:

        if mass < 0:
            raise ValueError("Mass cannot be negative.")

        force = mass * acceleration

        return SimulationResult(
            engine=self.name,
            experiment="Newton's Second Law",
            values={
                "mass": mass,
                "acceleration": acceleration,
                "force": force
            },
            units={
                "mass": "kg",
                "acceleration": "m/s²",
                "force": "N"
            }
        )

    def calculate_energy(
        self,
        mass: float,
        velocity: float,
        height: float = 0,
        gravity: float = 9.81
    ) -> SimulationResult:

        if mass < 0 or height < 0 or gravity < 0:
            raise ValueError("Invalid physical parameters.")

        kinetic = 0.5 * mass * velocity ** 2
        potential = mass * gravity * height

        return SimulationResult(
            engine=self.name,
            experiment="Mechanical Energy",
            values={
                "kinetic_energy": kinetic,
                "potential_energy": potential,
                "total_energy": kinetic + potential
            },
            units={
                "kinetic_energy": "J",
                "potential_energy": "J",
                "total_energy": "J"
            }
        )

    def calculate_projectile(
        self,
        velocity: float,
        angle_degrees: float,
        gravity: float = 9.81
    ) -> SimulationResult:

        from math import radians, sin, cos

        if velocity < 0 or gravity <= 0:
            raise ValueError("Invalid projectile parameters.")

        angle = radians(angle_degrees)

        horizontal = velocity * cos(angle)
        vertical = velocity * sin(angle)

        flight_time = (2 * vertical) / gravity
        maximum_height = vertical ** 2 / (2 * gravity)
        range_distance = horizontal * flight_time

        return SimulationResult(
            engine=self.name,
            experiment="Projectile Motion",
            values={
                "flight_time": flight_time,
                "maximum_height": maximum_height,
                "horizontal_range": range_distance
            },
            units={
                "flight_time": "s",
                "maximum_height": "m",
                "horizontal_range": "m"
            }
        )


if __name__ == "__main__":

    engine = PhysicsSimulationEngine()

    result = engine.calculate_motion(10, 2, 5)

    print("DESI∞ PHYSICS LABORATORY")
    print(result.to_dict())
