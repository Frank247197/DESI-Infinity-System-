
"""
DESI∞ MECHANICAL ENGINEERING SIMULATION
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict


@dataclass
class MechanicalResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class MechanicalSimulationEngine:

    def __init__(self):
        self.name = "DESI Mechanical Simulation Engine"

    def calculate_torque(self, force, distance, angle=90):

        from math import radians, sin

        torque = force * distance * sin(radians(angle))

        return MechanicalResult(
            self.name,
            "Torque Calculation",
            {
                "force": force,
                "distance": distance,
                "angle": angle,
                "torque": torque
            },
            {
                "force": "N",
                "distance": "m",
                "angle": "degrees",
                "torque": "N·m"
            }
        )

    def calculate_stress(self, force, area):

        if area <= 0:
            raise ValueError("Area must be positive.")

        stress = force / area

        return MechanicalResult(
            self.name,
            "Normal Stress",
            {"force": force, "area": area, "stress": stress},
            {"force": "N", "area": "m²", "stress": "Pa"}
        )

    def calculate_strain(self, original_length, change_length):

        if original_length <= 0:
            raise ValueError("Original length must be positive.")

        strain = change_length / original_length

        return MechanicalResult(
            self.name,
            "Linear Strain",
            {
                "original_length": original_length,
                "change_length": change_length,
                "strain": strain
            },
            {"length": "m", "strain": "dimensionless"}
        )

    def calculate_spring_force(self, spring_constant, displacement):

        if spring_constant < 0:
            raise ValueError("Spring constant cannot be negative.")

        force = -spring_constant * displacement

        return MechanicalResult(
            self.name,
            "Hooke's Law",
            {
                "spring_constant": spring_constant,
                "displacement": displacement,
                "restoring_force": force
            },
            {"spring_constant": "N/m", "displacement": "m",
             "restoring_force": "N"}
        )


if __name__ == "__main__":

    engine = MechanicalSimulationEngine()

    print(engine.calculate_torque(20, 0.5).to_dict())
