
"""
DESI∞ INSTRUMENTATION SIMULATION ENGINE
Batch 2 | Scientific Simulation
"""

from dataclasses import dataclass, asdict
from statistics import mean, pstdev


@dataclass
class InstrumentationResult:
    engine: str
    experiment: str
    values: dict
    units: dict
    status: str = "success"

    def to_dict(self):
        return asdict(self)


class InstrumentationSimulationEngine:

    def __init__(self):
        self.name = "DESI Instrumentation Engine"

    def calibrate_sensor(
        self, measured_value, reference_value
    ):

        error = measured_value - reference_value

        percentage_error = (
            abs(error) / abs(reference_value) * 100
            if reference_value != 0 else None
        )

        return InstrumentationResult(
            self.name,
            "Sensor Calibration",
            {
                "measured_value": measured_value,
                "reference_value": reference_value,
                "error": error,
                "percentage_error": percentage_error
            },
            {"values": "user-defined unit", "percentage_error": "%"}
        )

    def analyse_readings(self, readings):

        if not readings:
            raise ValueError("At least one reading is required.")

        average = mean(readings)

        return InstrumentationResult(
            self.name,
            "Measurement Analysis",
            {
                "readings": readings,
                "count": len(readings),
                "mean": average,
                "standard_deviation": pstdev(readings),
                "minimum": min(readings),
                "maximum": max(readings)
            },
            {"readings": "user-defined unit"}
        )

    def convert_temperature(self, value, unit):

        unit = unit.upper()

        if unit == "C":
            celsius = value
            fahrenheit = value * 9 / 5 + 32
            kelvin = value + 273.15

        elif unit == "F":
            celsius = (value - 32) * 5 / 9
            fahrenheit = value
            kelvin = celsius + 273.15

        elif unit == "K":
            if value < 0:
                raise ValueError("Kelvin cannot be negative.")

            kelvin = value
            celsius = value - 273.15
            fahrenheit = celsius * 9 / 5 + 32

        else:
            raise ValueError("Use C, F, or K.")

        return InstrumentationResult(
            self.name,
            "Temperature Conversion",
            {
                "celsius": celsius,
                "fahrenheit": fahrenheit,
                "kelvin": kelvin
            },
            {"temperature": "°C / °F / K"}
        )


if __name__ == "__main__":

    engine = InstrumentationSimulationEngine()

    print(engine.analyse_readings([20, 21, 19, 22, 20]).to_dict())
