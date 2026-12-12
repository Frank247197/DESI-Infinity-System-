class LaboratoryFishboneEngine:
    def __init__(self):
        self.version = "V6.2.0"

    def build_diagram(self, panel_type: str, values: dict[str, float | str]) -> dict[str, object]:
        panel = panel_type.strip().upper()
        if panel == "BMP":
            layout = {
                "upper_left": {"Na": values.get("Na", "ND"), "Cl": values.get("Cl", "ND"), "BUN": values.get("BUN", "ND"), "Glucose": values.get("Glucose", "ND")},
                "lower_left": {"K": values.get("K", "ND"), "HCO3": values.get("HCO3", "ND"), "Cr": values.get("Cr", "ND")},
                "right_prong": {"Ca": values.get("Ca", "ND")},
            }
        elif panel == "CBC":
            layout = {
                "upper_left": {"WBC": values.get("WBC", "ND"), "Hgb": values.get("Hgb", "ND")},
                "lower_left": {"Hct": values.get("Hct", "ND")},
                "right_prong": {"PLT": values.get("PLT", "ND")},
            }
        else:
            layout = {"upper_left": {}, "lower_left": {}, "right_prong": values}
        return {"version": self.version, "panel": panel, "fishbone": layout, "educational_only": True}
