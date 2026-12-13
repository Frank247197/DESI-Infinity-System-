from dataclasses import dataclass


@dataclass(frozen=True)
class HistologyEntry:
    tissue_id: str
    tissue_name: str
    stain: str
    architectural_features: list[str]
    source_ref: str


HISTOLOGY_TISSUES: dict[str, HistologyEntry] = {
    "H_EPITH_SIMPLE_SQ": HistologyEntry("H_EPITH_SIMPLE_SQ", "Simple Squamous Epithelium", "H&E", ["Single flattened cell layer", "thin diffusion barrier"], "Junqueira / Wheater Histology"),
    "H_MUSCLE_CARDIAC": HistologyEntry("H_MUSCLE_CARDIAC", "Cardiac Muscle", "H&E", ["Branched striated fibers", "central nuclei", "intercalated discs"], "Junqueira / Wheater Histology"),
}


class HistologyAtlas:
    def __init__(self):
        self.version = "V6.2.0"

    def lookup(self, tissue_id: str) -> HistologyEntry | None:
        return HISTOLOGY_TISSUES.get(tissue_id.strip().upper())
