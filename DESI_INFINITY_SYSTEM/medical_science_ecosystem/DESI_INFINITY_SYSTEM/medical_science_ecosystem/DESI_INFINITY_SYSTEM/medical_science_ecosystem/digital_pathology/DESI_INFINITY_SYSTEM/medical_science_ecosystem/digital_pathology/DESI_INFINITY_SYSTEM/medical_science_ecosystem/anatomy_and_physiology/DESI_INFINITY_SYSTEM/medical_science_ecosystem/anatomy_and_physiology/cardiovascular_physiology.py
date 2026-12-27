class CardiovascularPhysiology:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def cardiac_output_ml_min(self, heart_rate_bpm: float, stroke_volume_ml: float) -> dict[str, object]:
        co_ml = heart_rate_bpm * stroke_volume_ml
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "heart_rate_bpm": heart_rate_bpm,
            "stroke_volume_ml": stroke_volume_ml,
            "cardiac_output_ml_min": round(co_ml, 2),
            "cardiac_output_l_min": round(co_ml / 1000.0, 3),
            "clinical_authorization": False,
        }

    def mean_arterial_pressure(self, systolic_mmhg: float, diastolic_mmhg: float) -> dict[str, object]:
        map_val = diastolic_mmhg + (systolic_mmhg - diastolic_mmhg) / 3.0
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "systolic_mmhg": systolic_mmhg,
            "diastolic_mmhg": diastolic_mmhg,
            "map_mmhg": round(map_val, 2),
            "formula": "DBP + (SBP - DBP) / 3",
            "clinical_authorization": False,
        }
