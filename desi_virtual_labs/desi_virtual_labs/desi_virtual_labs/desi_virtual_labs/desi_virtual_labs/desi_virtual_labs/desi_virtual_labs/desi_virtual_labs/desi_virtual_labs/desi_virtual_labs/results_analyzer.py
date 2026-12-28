
"""Scientific results analysis engine."""

from statistics import mean, stdev

from .models import Measurement


class ResultsAnalyzer:
    def analyze(self, measurements: list[Measurement]) -> dict:
        if not measurements:
            raise ValueError("No measurements supplied.")

        units = {item.unit for item in measurements}
        if len(units) != 1:
            raise ValueError("Measurements must use the same unit.")

        values = [item.value for item in measurements]

        return {
            "count": len(values),
            "unit": measurements[0].unit,
            "mean": mean(values),
            "minimum": min(values),
            "maximum": max(values),
            "standard_deviation": stdev(values) if len(values) > 1 else 0.0,
        }
