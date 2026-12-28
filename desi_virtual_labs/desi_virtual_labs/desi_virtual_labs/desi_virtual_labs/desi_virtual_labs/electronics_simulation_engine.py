
"""
DESI∞ ELECTRONICS SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict


@dataclass
class ElectronicsResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class ElectronicsSimulationEngine:

    def __init__(self):
        self.name = "DESI Electronics Simulation Engine"

    def ohms_law(self, voltage=None, current=None, resistance=None):

        supplied = sum(x is not None for x in
                       [voltage, current, resistance])

        if supplied != 2:
            raise ValueError("Supply exactly two electrical values.")

        if voltage is None:
            if resistance < 0:
                raise ValueError("Resistance cannot be negative.")
            voltage = current * resistance

        elif current is None:
            if resistance <= 0:
                raise ValueError("Resistance must be positive.")
            current = voltage / resistance

        elif resistance is None:
            if current == 0:
                raise ValueError("Current cannot be zero.")
            resistance = voltage / current

        return ElectronicsResult(
            self.name,
            "Ohm's Law",
            {
                "voltage": voltage,
                "current": current,
                "resistance": resistance
            },
            {
                "voltage": "V",
                "current": "A",
                "resistance": "Ω"
            }
        )

    def electrical_power(self, voltage, current):

        power = voltage * current

        return ElectronicsResult(
            self.name,
            "Electrical Power",
            {
                "voltage": voltage,
                "current": current,
                "power": power
            },
            {
                "voltage": "V",
                "current": "A",
                "power": "W"
            }
        )

    def resistor_series(self, resistances):

        if not resistances or any(r < 0 for r in resistances):
            raise ValueError("Provide valid resistor values.")

        total = sum(resistances)

        return ElectronicsResult(
            self.name,
            "Series Resistance",
            {"resistors": resistances, "total_resistance": total},
            {"resistance": "Ω"}
        )

    def resistor_parallel(self, resistances):

        if not resistances or any(r <= 0 for r in resistances):
            raise ValueError("Resistances must be positive.")

        total = 1 / sum(1 / r for r in resistances)

        return ElectronicsResult(
            self.name,
            "Parallel Resistance",
            {"resistors": resistances, "total_resistance": total},
            {"resistance": "Ω"}
        )


if __name__ == "__main__":

    engine = ElectronicsSimulationEngine()
    print(engine.ohms_law(voltage=12, resistance=4).to_dict())
