from DESI_INFINITY_SYSTEM.medical_science_ecosystem.atlas_medical_lab_bridge import (
    SYSTEM_NAME,
    SUBSYSTEM_NAME,
    LOCKED_VERSION,
    MedicalLabBridge,
)


class EcosystemRegistry:
    def __init__(self):
        self.system_name = SYSTEM_NAME
        self.intelligence = SUBSYSTEM_NAME
        self.version = LOCKED_VERSION
        self.bridge = MedicalLabBridge()
        self.subsystems: dict[str, str] = {
            "medical_security": "Clinical safety boundary, audit log, privacy & permissions",
            "laboratory_intelligence": "Lab master engine, fishbone root-cause, reference ranges, unit converter & QC",
            "hematology": "Hematology & coagulation educational reference",
            "clinical_chemistry": "Electrolyte & anion gap computation",
            "digital_pathology": "Histology atlas & slide metadata engine",
            "anatomy_and_physiology": "Cardiovascular, respiratory & neuroanatomy models",
            "microbiology": "Microbiology organism taxonomy",
            "surgical_research": "Neurosurgery, cardiothoracic & virtual theatre modules",
            "medical_research": "PubMed connector, evidence verification & journal indexer",
            "biomedical_engineering": "Signal SNR & biomechanics models",
            "molecular_and_nanomedicine": "Nanocarrier research profiles",
            "scientific_visualization": "Research scatter plot specification builder",
            "medical_education": "Curriculum units & educational case study runner",
            "medical_ai_agents": "Orchestrator & 15 specialized medical intelligence agents",
        }

    def summary(self) -> dict[str, object]:
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "lab_recognized": self.bridge.recognize_lab()["recognized"],
            "subsystems_count": len(self.subsystems),
            "subsystems": self.subsystems,
            "clinical_authorization": False,
        }
