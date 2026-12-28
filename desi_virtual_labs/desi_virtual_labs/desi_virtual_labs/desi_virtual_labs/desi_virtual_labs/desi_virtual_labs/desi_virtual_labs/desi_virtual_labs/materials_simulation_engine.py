
"""
DESI∞ MATERIALS SCIENCE SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict


@dataclass
class MaterialsResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class MaterialsSimulationEngine:

    def __init__(self):
        self.name = "DESI Materials Science Engine"

    def calculate_density(self, mass, volume):

        if mass < 0 or volume <= 0:
            raise ValueError("Invalid material measurements.")

        density = mass / volume

        return MaterialsResult(
            self.name,
            "Material Density",
            {"mass": mass, "volume": volume, "density": density},
            {"mass": "kg", "volume": "m³", "density": "kg/m³"}
        )

    def calculate_youngs_modulus(self, stress, strain):

        if strain == 0:
            raise ValueError("Strain cannot be zero.")

        modulus = stress / strain

        return MaterialsResult(
            self.name,
            "Young's Modulus",
            {"stress": stress, "strain": strain,
             "youngs_modulus": modulus},
            {"stress": "Pa", "strain": "dimensionless",
             "youngs_modulus": "Pa"}
        )

    def calculate_thermal_expansion(
        self, original_length, coefficient, temperature_change
    ):

        if original_length < 0 or coefficient < 0:
            raise ValueError("Invalid expansion parameters.")

        expansion = (
            original_length * coefficient * temperature_change
        )

        final_length = original_length + expansion

        return MaterialsResult(
            self.name,
            "Linear Thermal Expansion",
            {
                "original_length": original_length,
                "expansion": expansion,
                "final_length": final_length
            },
            {"length": "m", "expansion": "m"}
        )

    def calculate_mass_from_density(self, density, volume):

        if density < 0 or volume < 0:
            raise ValueError("Values cannot be negative.")

        mass = density * volume

        return MaterialsResult(
            self.name,
            "Mass and Density Relationship",
            {"density": density, "volume": volume, "mass": mass},
            {"density": "kg/m³", "volume": "m³", "mass": "kg"}
        )


if __name__ == "__main__":

    engine = MaterialsSimulationEngine()

    print(engine.calculate_density(10, 0.002).to_dict())
