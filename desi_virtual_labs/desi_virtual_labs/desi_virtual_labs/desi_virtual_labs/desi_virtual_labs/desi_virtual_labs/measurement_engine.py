
"""Scientific measurement validation engine."""

import math

from .errors import MeasurementError
from .models import Measurement


class MeasurementEngine:
    def create(
        self,
        name: str,
        value: float,
        unit: str,
        uncertainty: float = 0.0,
    ) -> Measurement:
        if not name.strip() or not unit.strip():
            raise MeasurementError("Measurement name and unit are required.")

        if not math.isfinite(value) or not math.isfinite(uncertainty):
            raise MeasurementError("Measurement values must be finite.")

        if uncertainty < 0:
            raise MeasurementError("Uncertainty cannot be negative.")

        return Measurement(
            name=name.strip(),
            value=float(value),
            unit=unit.strip(),
            uncertainty=float(uncertainty),
        )
