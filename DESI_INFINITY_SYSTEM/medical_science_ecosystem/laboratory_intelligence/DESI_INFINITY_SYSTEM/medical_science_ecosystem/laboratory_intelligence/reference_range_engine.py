from dataclasses import dataclass


@dataclass(frozen=True)
class ReferenceInterval:
    analyte: str
    low: float
    high: float
    unit: str
    population: str
    source_note: str


DEFAULT_INTERVALS: dict[str, ReferenceInterval] = {
    "SODIUM": ReferenceInterval("Sodium (Na+)", 136.0, 145.0, "mmol/L", "adult_reference", "Educational laboratory reference range"),
    "POTASSIUM": ReferenceInterval("Potassium (K+)", 3.5, 5.1, "mmol/L", "adult_reference", "Educational laboratory reference range"),
    "HEMOGLOBIN": ReferenceInterval("Hemoglobin", 12.0, 17.5, "g/dL", "general_reference", "Educational hematology reference range"),
    "PLATELETS": ReferenceInterval("Platelets", 150.0, 450.0, "10^3/uL", "general_reference", "Educational hematology reference range"),
}


class ReferenceRangeEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.intervals = dict(DEFAULT_INTERVALS)

    def evaluate(self, analyte_key: str, value: float) -> dict[str, object]:
        key = analyte_key.strip().upper()
        interval = self.intervals.get(key)
        if not interval:
            return {
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "analyte_key": key,
                "found": False,
            }
        if value < interval.low:
            flag = "below_reference"
        elif value > interval.high:
            flag = "above_reference"
        else:
            flag = "within_reference"
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "analyte": interval.analyte,
            "value": value,
            "unit": interval.unit,
            "reference_low": interval.low,
            "reference_high": interval.high,
            "flag": flag,
            "source_note": interval.source_note,
            "clinical_authorization": False,
        }
