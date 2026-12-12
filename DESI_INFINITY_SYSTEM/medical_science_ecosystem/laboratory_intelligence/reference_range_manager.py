from dataclasses import dataclass


@dataclass(frozen=True)
class ReferenceInterval:
    analyte: str
    low: float
    high: float
    unit: str
    population: str
    method: str
    source: str


class ReferenceRangeManager:
    def __init__(self):
        self.version = "V6.2.0"
        self._ranges: list[ReferenceInterval] = [
            ReferenceInterval("glucose", 70.0, 99.0, "mg/dL", "adult_fasting", "enzymatic_hexokinase", "ADA/Tietz Reference"),
            ReferenceInterval("hemoglobin", 13.5, 17.5, "g/dL", "adult_male", "automated_cyanmethemoglobin", "ICSH Reference"),
            ReferenceInterval("hemoglobin", 12.0, 16.0, "g/dL", "adult_female", "automated_cyanmethemoglobin", "ICSH Reference"),
        ]

    def evaluate(self, analyte: str, value: float, population: str = "adult_fasting") -> dict[str, object]:
        matches = [r for r in self._ranges if r.analyte == analyte.lower() and r.population == population]
        if not matches:
            return {"version": self.version, "found": False, "analyte": analyte, "population": population}
        ref = matches[0]
        status = "normal" if ref.low <= value <= ref.high else ("low" if value < ref.low else "high")
        return {
            "version": self.version,
            "found": True,
            "analyte": ref.analyte,
            "value": value,
            "unit": ref.unit,
            "status": status,
            "interval": {"low": ref.low, "high": ref.high},
            "population": ref.population,
            "method": ref.method,
            "source": ref.source,
            "educational_only": True,
        }
