
"""
DESI∞ BIOLOGY SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class BiologyResult:
    engine: str
    experiment: str
    values: dict[str, Any]
    units: dict[str, str]
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class BiologySimulationEngine:

    def __init__(self):
        self.name = "DESI Biology Simulation Engine"

    def population_growth(
        self,
        initial_population: float,
        growth_rate: float,
        time: float
    ) -> BiologyResult:

        import math

        if initial_population < 0 or time < 0:
            raise ValueError("Invalid population parameters.")

        population = (
            initial_population * math.exp(growth_rate * time)
        )

        return BiologyResult(
            self.name,
            "Exponential Population Growth",
            {
                "initial_population": initial_population,
                "growth_rate": growth_rate,
                "time": time,
                "final_population": population
            },
            {
                "population": "individuals",
                "growth_rate": "per time unit",
                "time": "time units"
            }
        )

    def calculate_magnification(
        self,
        image_size: float,
        actual_size: float
    ) -> BiologyResult:

        if image_size < 0 or actual_size <= 0:
            raise ValueError("Invalid microscopy measurements.")

        magnification = image_size / actual_size

        return BiologyResult(
            self.name,
            "Microscope Magnification",
            {
                "image_size": image_size,
                "actual_size": actual_size,
                "magnification": magnification
            },
            {
                "image_size": "same length unit",
                "actual_size": "same length unit",
                "magnification": "×"
            }
        )

    def calculate_percentage_change(
        self,
        initial_value: float,
        final_value: float
    ) -> BiologyResult:

        if initial_value == 0:
            raise ValueError("Initial value cannot be zero.")

        change = (
            (final_value - initial_value)
            / initial_value
        ) * 100

        return BiologyResult(
            self.name,
            "Biological Percentage Change",
            {
                "initial_value": initial_value,
                "final_value": final_value,
                "percentage_change": change
            },
            {
                "values": "user-defined unit",
                "percentage_change": "%"
            }
        )

    def calculate_bmi(
        self,
        mass_kg: float,
        height_metres: float
    ) -> BiologyResult:

        if mass_kg <= 0 or height_metres <= 0:
            raise ValueError("Measurements must be positive.")

        bmi = mass_kg / height_metres ** 2

        return BiologyResult(
            self.name,
            "Body Mass Index Calculation",
            {
                "mass": mass_kg,
                "height": height_metres,
                "bmi": bmi
            },
            {
                "mass": "kg",
                "height": "m",
                "bmi": "kg/m²"
            }
        )


if __name__ == "__main__":

    engine = BiologySimulationEngine()

    print(engine.calculate_magnification(40, 2).to_dict())
