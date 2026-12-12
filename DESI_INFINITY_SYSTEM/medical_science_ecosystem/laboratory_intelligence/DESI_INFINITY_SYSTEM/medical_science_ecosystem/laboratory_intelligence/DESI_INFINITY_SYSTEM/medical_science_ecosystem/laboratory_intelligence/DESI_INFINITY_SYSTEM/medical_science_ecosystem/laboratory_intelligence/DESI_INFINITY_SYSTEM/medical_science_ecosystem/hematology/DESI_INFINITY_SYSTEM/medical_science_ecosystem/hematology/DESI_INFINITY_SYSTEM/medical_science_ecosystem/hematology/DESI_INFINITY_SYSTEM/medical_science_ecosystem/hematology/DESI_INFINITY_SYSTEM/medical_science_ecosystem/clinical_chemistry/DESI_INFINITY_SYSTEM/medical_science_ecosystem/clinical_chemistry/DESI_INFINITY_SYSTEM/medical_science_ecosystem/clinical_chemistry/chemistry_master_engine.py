from DESI_INFINITY_SYSTEM.medical_science_ecosystem.clinical_chemistry.electrolyte_knowledge import ElectrolyteKnowledge


class ChemistryMasterEngine:
    def __init__(self):
        self.version = "V6.2.0"
        self.electrolytes = ElectrolyteKnowledge()

    def anion_gap(self, na: float, cl: float, hco3: float, k: float | None = None) -> dict[str, object]:
        base_ag = (na + (k or 0.0)) - (cl + hco3)
        return {
            "version": self.version,
            "formula": "(Na + [K]) - (Cl + HCO3)",
            "includes_potassium": k is not None,
            "anion_gap_mmol_L": round(base_ag, 2),
            "educational_only": True,
        }
