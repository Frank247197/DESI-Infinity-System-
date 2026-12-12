from DESI_INFINITY_SYSTEM.medical_science_ecosystem.hematology.blood_cell_knowledge import BloodCellKnowledge
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.hematology.coagulation_knowledge import CoagulationKnowledge


class HematologyMasterEngine:
    def __init__(self):
        self.version = "V6.2.0"
        self.morphology = BloodCellKnowledge()
        self.coagulation = CoagulationKnowledge()

    def overview(self) -> dict[str, object]:
        return {
            "system": "DESI∞ INFINITY SYSTEM",
            "intelligence": "ATLAS",
            "version": self.version,
            "subsystem": "hematology",
            "cell_types": list(self.morphology.catalog.keys()),
            "coagulation_assays": list(self.coagulation.get_assay(k).name for k in ("PT_INR", "APTT") if self.coagulation.get_assay(k)),
        }
