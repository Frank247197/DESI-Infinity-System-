class PhysiologySimulator:
    def __init__(self):
        self.version = "V6.2.0"
        self.mode = "educational_and_research_simulation"

    def cardiac_output_ml_min(self, heart_rate_bpm: float, stroke_volume_ml: float) -> dict[str, object]:
        co_ml = heart_rate_bpm * stroke_volume_ml
        return {
            "version": self.version,
            "mode": self.mode,
            "heart_rate_bpm": heart_rate_bpm,
            "stroke_volume_ml": stroke_volume_ml,
            "cardiac_output_ml_min": round(co_ml, 1),
            "cardiac_output_l_min": round(co_ml / 1000.0, 2),
            "clinical_patient_twin_validated": False,
        }
