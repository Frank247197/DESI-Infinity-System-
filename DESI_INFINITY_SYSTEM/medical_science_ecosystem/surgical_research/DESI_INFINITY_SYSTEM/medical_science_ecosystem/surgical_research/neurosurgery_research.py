from dataclasses import dataclass


@dataclass(frozen=True)
class NeuroSurgicalModule:
    code: str
    title: str
    anatomical_focus: str
    simulation_scope: str
    source_ref: str


NEURO_MODULES: dict[str, NeuroSurgicalModule] = {
    "CRANIOTOMY_3D": NeuroSurgicalModule(
        "CRANIOTOMY_3D",
        "Pterional & Cortical Mapping Simulation",
        "Cerebral cortex, sylvian fissure, and motor/language pathways",
        "Educational 3D anatomical navigation and surgical step rehearsal; not clinical authorization.",
        "Rhoton Cranial Anatomy / Educational Surgical Atlas",
    ),
    "SPINAL_DECOMP": NeuroSurgicalModule(
        "SPINAL_DECOMP",
        "Cervical & Lumbar Canal Decompression Model",
        "Vertebral lamina, dura mater, and nerve root relationships",
        "Research and trainee anatomical relationship exploration.",
        "Educational Spine Biomechanics Reference",
    ),
}


class NeurosurgeryResearch:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_module(self, code: str) -> NeuroSurgicalModule | None:
        return NEURO_MODULES.get(code.strip().upper())
