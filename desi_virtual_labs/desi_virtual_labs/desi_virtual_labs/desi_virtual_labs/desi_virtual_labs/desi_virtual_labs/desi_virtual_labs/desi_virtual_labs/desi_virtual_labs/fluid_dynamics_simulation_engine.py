
"""
DESI∞ FLUID DYNAMICS SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict


@dataclass
class FluidResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class FluidDynamicsSimulationEngine:

    def __init__(self):
        self.name = "DESI Fluid Dynamics Engine"

    def calculate_pressure(self, force, area):

        if area <= 0:
            raise ValueError("Area must be positive.")

        pressure = force / area

        return FluidResult(
            self.name,
            "Pressure",
            {"force": force, "area": area, "pressure": pressure},
            {"force": "N", "area": "m²", "pressure": "Pa"}
        )

    def hydrostatic_pressure(
        self, density, depth, gravity=9.81
    ):

        if min(density, depth, gravity) < 0:
            raise ValueError("Invalid fluid parameters.")

        pressure = density * gravity * depth

        return FluidResult(
            self.name,
            "Hydrostatic Pressure",
            {"density": density, "depth": depth,
             "pressure": pressure},
            {"density": "kg/m³", "depth": "m", "pressure": "Pa"}
        )

    def calculate_flow_rate(self, area, velocity):

        if area < 0:
            raise ValueError("Area cannot be negative.")

        flow_rate = area * velocity

        return FluidResult(
            self.name,
            "Volumetric Flow Rate",
            {"area": area, "velocity": velocity,
             "flow_rate": flow_rate},
            {"area": "m²", "velocity": "m/s",
             "flow_rate": "m³/s"}
        )

    def bernoulli_pressure(
        self, pressure, density, velocity_1, velocity_2
    ):

        if density < 0:
            raise ValueError("Density cannot be negative.")

        final_pressure = (
            pressure
            + 0.5 * density *
            (velocity_1 ** 2 - velocity_2 ** 2)
        )

        return FluidResult(
            self.name,
            "Bernoulli Pressure Relationship",
            {
                "initial_pressure": pressure,
                "final_pressure": final_pressure,
                "initial_velocity": velocity_1,
                "final_velocity": velocity_2
            },
            {"pressure": "Pa", "velocity": "m/s"}
        )


if __name__ == "__main__":

    engine = FluidDynamicsSimulationEngine()

    print(engine.hydrostatic_pressure(1000, 5).to_dict())
