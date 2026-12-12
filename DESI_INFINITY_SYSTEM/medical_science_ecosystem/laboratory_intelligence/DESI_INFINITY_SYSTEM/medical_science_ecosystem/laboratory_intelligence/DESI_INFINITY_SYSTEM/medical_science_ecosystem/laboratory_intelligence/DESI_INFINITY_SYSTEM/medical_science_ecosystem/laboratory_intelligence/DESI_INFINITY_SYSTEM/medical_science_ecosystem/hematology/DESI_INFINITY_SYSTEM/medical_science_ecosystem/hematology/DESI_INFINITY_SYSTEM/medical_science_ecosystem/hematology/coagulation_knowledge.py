from dataclasses import dataclass


@dataclass(frozen=True)
class CoagulationAssay:
    name: str
    pathway: str
    specimen_tube: str
    educational_summary: str
    source_ref: str


ASSAYS: dict[str, CoagulationAssay] = {
    "PT_INR": CoagulationAssay("Prothrombin Time / INR", "Extrinsic & Common", "Light Blue (3.2% Sodium Citrate)", "Assesses factors II, V, VII, X and monitors warfarin therapy in educational cases.", "ISTH / CLSI H21"),
    "APTT": CoagulationAssay("Activated Partial Thromboplastin Time", "Intrinsic & Common", "Light Blue (3.2% Sodium Citrate)", "Assesses factors VIII, IX, XI, XII and unfractionated heparin response in simulations.", "ISTH / CLSI H21"),
}


class CoagulationKnowledge:
    def __init__(self):
        self.version = "V6.2.0"

    def get_assay(self, code: str) -> CoagulationAssay | None:
        return ASSAYS.get(code.strip().upper())
