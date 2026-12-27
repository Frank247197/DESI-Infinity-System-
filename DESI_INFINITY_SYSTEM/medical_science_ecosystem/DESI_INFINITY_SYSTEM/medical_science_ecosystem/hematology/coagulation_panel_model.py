class CoagulationPanelModel:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def assess_coag_profile(
        self,
        pt_sec: float | None = None,
        inr: float | None = None,
        aptt_sec: float | None = None,
        fibrinogen_mg_dl: float | None = None,
    ) -> dict[str, object]:
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "pt_sec": pt_sec,
            "inr": inr,
            "aptt_sec": aptt_sec,
            "fibrinogen_mg_dl": fibrinogen_mg_dl,
            "mode": "educational_modeling_only",
            "clinical_authorization": False,
        }
