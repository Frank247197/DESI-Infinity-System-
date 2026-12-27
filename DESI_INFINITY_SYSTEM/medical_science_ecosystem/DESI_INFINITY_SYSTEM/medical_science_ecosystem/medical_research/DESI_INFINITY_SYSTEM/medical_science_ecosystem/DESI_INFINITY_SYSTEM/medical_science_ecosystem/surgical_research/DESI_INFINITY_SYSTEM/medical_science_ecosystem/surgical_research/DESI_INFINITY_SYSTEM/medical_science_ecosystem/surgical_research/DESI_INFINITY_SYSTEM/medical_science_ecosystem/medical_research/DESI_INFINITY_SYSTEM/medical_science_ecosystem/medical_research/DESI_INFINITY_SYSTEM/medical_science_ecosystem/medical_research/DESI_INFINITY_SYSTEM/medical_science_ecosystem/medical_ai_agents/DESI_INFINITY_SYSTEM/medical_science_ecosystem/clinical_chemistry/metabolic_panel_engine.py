class MetabolicPanelEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def corrected_calcium_mg_dl(self, total_calcium_mg_dl: float, albumin_g_dl: float) -> dict[str, object]:
        corrected = total_calcium_mg_dl + 0.8 * (4.0 - albumin_g_dl)
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "total_calcium_mg_dl": total_calcium_mg_dl,
            "albumin_g_dl": albumin_g_dl,
            "corrected_calcium_mg_dl": round(corrected, 2),
            "formula": "Ca + 0.8 * (4.0 - Albumin)",
            "clinical_authorization": False,
        }

    def serum_osmolality_calc(
        self,
        sodium_mmol_l: float,
        glucose_mg_dl: float,
        bun_mg_dl: float,
    ) -> dict[str, object]:
        osm = 2.0 * sodium_mmol_l + (glucose_mg_dl / 18.0) + (bun_mg_dl / 2.8)
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "calculated_osmolality_mosm_kg": round(osm, 1),
            "formula": "2*Na + (Glucose/18) + (BUN/2.8)",
            "clinical_authorization": False,
        }
