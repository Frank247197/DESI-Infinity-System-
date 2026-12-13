CONVERSION_FACTORS: dict[tuple[str, str], tuple[float, str]] = {
    ("MG_DL", "MMOL_L_GLUCOSE"): (0.0555, "Glucose mg/dL to mmol/L"),
    ("G_DL", "G_L"): (10.0, "Mass concentration g/dL to g/L"),
    ("MMOL_L", "MEQ_L_MONOVALENT"): (1.0, "Monovalent ion mmol/L to mEq/L"),
    ("UMOL_L", "MG_DL_CREATININE"): (0.0113, "Creatinine umol/L to mg/dL"),
}


class LabUnitConverter:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def convert(self, value: float, from_unit: str, to_unit: str) -> dict[str, object]:
        pair = (from_unit.strip().upper(), to_unit.strip().upper())
        entry = CONVERSION_FACTORS.get(pair)
        if not entry:
            return {
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "converted": False,
                "from_unit": from_unit,
                "to_unit": to_unit,
            }
        factor, description = entry
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "converted": True,
            "input_value": value,
            "output_value": round(value * factor, 6),
            "factor": factor,
            "from_unit": pair[0],
            "to_unit": pair[1],
            "description": description,
        }
