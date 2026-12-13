class ElectrolyteAnionGapEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def compute_anion_gap(self, sodium: float, chloride: float, bicarbonate: float, potassium: float | None = None) -> dict[str, object]:
        ag_no_k = sodium - (chloride + bicarbonate)
        result: dict[str, object] = {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "anion_gap_mmol_l": round(ag_no_k, 2),
            "formula": "Na - (Cl + HCO3)",
            "clinical_authorization": False,
        }
        if potassium is not None:
            result["anion_gap_with_k_mmol_l"] = round((sodium + potassium) - (chloride + bicarbonate), 2)
        return result
