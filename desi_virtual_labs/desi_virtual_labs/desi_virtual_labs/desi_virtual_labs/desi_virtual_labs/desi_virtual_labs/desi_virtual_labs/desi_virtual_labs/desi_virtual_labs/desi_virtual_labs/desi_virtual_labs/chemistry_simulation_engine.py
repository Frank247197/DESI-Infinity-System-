
"""
DESI∞ CHEMISTRY SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class ChemistryResult:
    engine: str
    experiment: str
    values: dict[str, Any]
    units: dict[str, str]
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class ChemistrySimulationEngine:

    def __init__(self):
        self.name = "DESI Chemistry Simulation Engine"

    def calculate_moles(
        self,
        mass: float,
        molar_mass: float
    ) -> ChemistryResult:

        if mass < 0 or molar_mass <= 0:
            raise ValueError("Invalid mass or molar mass.")

        moles = mass / molar_mass

        return ChemistryResult(
            self.name,
            "Amount of Substance",
            {
                "mass": mass,
                "molar_mass": molar_mass,
                "moles": moles
            },
            {
                "mass": "g",
                "molar_mass": "g/mol",
                "moles": "mol"
            }
        )

    def calculate_concentration(
        self,
        moles: float,
        volume_litres: float
    ) -> ChemistryResult:

        if moles < 0 or volume_litres <= 0:
            raise ValueError("Invalid concentration parameters.")

        concentration = moles / volume_litres

        return ChemistryResult(
            self.name,
            "Molar Concentration",
            {
                "moles": moles,
                "volume": volume_litres,
                "concentration": concentration
            },
            {
                "moles": "mol",
                "volume": "L",
                "concentration": "mol/L"
            }
        )

    def calculate_dilution(
        self,
        initial_concentration: float,
        initial_volume: float,
        final_volume: float
    ) -> ChemistryResult:

        if min(initial_concentration, initial_volume) < 0:
            raise ValueError("Values cannot be negative.")

        if final_volume <= 0:
            raise ValueError("Final volume must be positive.")

        final_concentration = (
            initial_concentration * initial_volume
        ) / final_volume

        return ChemistryResult(
            self.name,
            "Solution Dilution",
            {
                "initial_concentration": initial_concentration,
                "initial_volume": initial_volume,
                "final_volume": final_volume,
                "final_concentration": final_concentration
            },
            {
                "concentration": "mol/L",
                "volume": "L"
            }
        )

    def calculate_ideal_gas(
        self,
        pressure: float,
        volume: float,
        temperature: float,
        gas_constant: float = 8.314
    ) -> ChemistryResult:

        if pressure <= 0 or volume <= 0 or temperature <= 0:
            raise ValueError("Parameters must be positive.")

        moles = (
            pressure * volume
        ) / (gas_constant * temperature)

        return ChemistryResult(
            self.name,
            "Ideal Gas Law",
            {
                "pressure": pressure,
                "volume": volume,
                "temperature": temperature,
                "moles": moles
            },
            {
                "pressure": "Pa",
                "volume": "m³",
                "temperature": "K",
                "moles": "mol"
            }
        )


if __name__ == "__main__":

    engine = ChemistrySimulationEngine()

    print(engine.calculate_moles(18, 18).to_dict())
