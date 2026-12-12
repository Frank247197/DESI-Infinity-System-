CONVERSIONS: dict[tuple[str, str, str], float] = {
    ("glucose", "mg/dL", "mmol/L"): 0.0555,
    ("glucose", "mmol/L", "mg/dL"): 18.0182,
    ("creatinine", "mg/dL", "umol/L"): 88.4,
    ("creatinine", "umol/L", "mg/dL"): 1.0 / 88.4,
    ("hemoglobin", "g/dL", "g/L"): 10.0,
    ("hemoglobin", "g/L", "g/dL"): 0.1,
}


class LaboratoryUnitsConverter:
    def __init__(self):
        self.version = "V6.2.0"

    def convert(self, analyte: str, value: float, from_unit: str, to_unit: str) -> dict[str, object]:
        key = (analyte.strip().lower(), from_unit.strip(), to_unit.strip())
        if from_unit.strip() == to_unit.strip():
            return {"version": self.version, "analyte": analyte, "value": round(value, 4), "unit": to_unit, "factor": 1.0}
        factor = CONVERSIONS.get(key)
        if factor is None:
            return {"version": self.version, "error": f"Unsupported conversion {key}", "valid": False}
        return {
            "version": self.version,
            "analyte": analyte,
            "input_value": value,
            "input_unit": from_unit,
            "output_value": round(value * factor, 4),
            "output_unit": to_unit,
            "factor": factor,
            "valid": True,
        }
