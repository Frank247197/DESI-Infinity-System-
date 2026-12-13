from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


SYSTEM_NAME = "DESI∞ INFINITY SYSTEM"
SUBSYSTEM_NAME = "ATLAS Medical Intelligence"
LOCKED_VERSION = "V6.2.0"


@dataclass
class MedicalLabBridge:
    system_name: str = SYSTEM_NAME
    intelligence: str = SUBSYSTEM_NAME
    version: str = LOCKED_VERSION
    registered_labs: dict[str, dict[str, Any]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.register_lab(
            lab_code="ATLAS_MED_LAB_V6_2_0",
            title="ATLAS Medical & Laboratory Intelligence Hub",
            domains=[
                "laboratory_intelligence",
                "hematology",
                "clinical_chemistry",
                "microbiology",
                "digital_pathology",
                "anatomy_and_physiology",
                "surgical_research",
                "medical_research",
                "biomedical_engineering",
                "molecular_and_nanomedicine",
                "scientific_visualization",
                "medical_education",
                "medical_ai_agents",
            ],
            governance={
                "educational_and_research_only": True,
                "autonomous_clinical_authorization": False,
                "traceable_citations_required": True,
            },
        )

    def register_lab(
        self,
        lab_code: str,
        title: str,
        domains: list[str],
        governance: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        record = {
            "lab_code": lab_code,
            "title": title,
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "domains": domains,
            "governance": governance
            or {
                "educational_and_research_only": True,
                "autonomous_clinical_authorization": False,
                "traceable_citations_required": True,
            },
        }
        self.registered_labs[lab_code] = record
        return record

    def recognize_lab(self, lab_code: str = "ATLAS_MED_LAB_V6_2_0") -> dict[str, Any]:
        lab = self.registered_labs.get(lab_code)
        if lab is None:
            return {
                "recognized": False,
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "lab_code": lab_code,
            }
        return {
            "recognized": True,
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "lab": lab,
        }


def attach_medical_lab_to_atlas(atlas_obj: Any, lab_code: str = "ATLAS_MED_LAB_V6_2_0") -> Any:
    bridge = MedicalLabBridge()
    recognition = bridge.recognize_lab(lab_code)
    setattr(atlas_obj, "system", SYSTEM_NAME)
    setattr(atlas_obj, "intelligence", SUBSYSTEM_NAME)
    setattr(atlas_obj, "version", LOCKED_VERSION)
    setattr(atlas_obj, "medical_lab_bridge", bridge)
    setattr(atlas_obj, "medical_lab", recognition.get("lab"))
    setattr(atlas_obj, "medical_lab_recognized", recognition["recognized"])
    return atlas_obj
