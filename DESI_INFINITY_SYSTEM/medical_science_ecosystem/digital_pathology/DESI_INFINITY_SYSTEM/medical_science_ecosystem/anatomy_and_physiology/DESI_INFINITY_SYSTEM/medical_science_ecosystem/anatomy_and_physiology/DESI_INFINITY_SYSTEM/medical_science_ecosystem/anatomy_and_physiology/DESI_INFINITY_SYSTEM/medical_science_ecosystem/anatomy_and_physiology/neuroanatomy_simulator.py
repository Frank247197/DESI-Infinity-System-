from dataclasses import dataclass


@dataclass(frozen=True)
class NeuroRegion:
    code: str
    name: str
    lobe_or_division: str
    primary_functions: list[str]
    source_ref: str


NEURO_REGIONS: dict[str, NeuroRegion] = {
    "PRECENTRAL_GYRUS": NeuroRegion(
        "PRECENTRAL_GYRUS",
        "Primary Motor Cortex (M1)",
        "Frontal lobe",
        ["Voluntary motor execution", "Somatotopic corticospinal organization"],
        "Educational Neuroanatomy Reference",
    ),
    "BROCA_AREA": NeuroRegion(
        "BROCA_AREA",
        "Inferior Frontal Gyrus (Pars Opercularis / Triangularis)",
        "Dominant frontal lobe",
        ["Motor speech production", "Syntactic language processing"],
        "Educational Neuroanatomy Reference",
    ),
}


class NeuroanatomySimulator:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_region(self, code: str) -> NeuroRegion | None:
        return NEURO_REGIONS.get(code.strip().upper())
