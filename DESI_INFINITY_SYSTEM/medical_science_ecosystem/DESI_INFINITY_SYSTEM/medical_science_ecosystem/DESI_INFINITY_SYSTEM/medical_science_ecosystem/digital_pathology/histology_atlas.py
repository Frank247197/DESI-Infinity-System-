from dataclasses import dataclass


@dataclass(frozen=True)
class HistologyEntry:
    code: str
    tissue: str
    stain: str
    features: list[str]
    source_ref: str


HISTOLOGY_ATLAS: dict[str, HistologyEntry] = {
    "STRAT_SQUAM_EPITH": HistologyEntry(
        "STRAT_SQUAM_EPITH",
        "Stratified Squamous Epithelium",
        "H&E",
        ["Basal proliferative layer", "Maturation gradient toward surface", "Intact basement membrane"],
        "Educational Digital Pathology Atlas",
    ),
    "NEPHRON_GLOMERULUS": HistologyEntry(
        "NEPHRON_GLOMERULUS",
        "Renal Glomerulus & Bowman Capsule",
        "PAS / H&E",
        ["Capillary tuft loops", "Mesangial matrix", "Parietal epithelial lining"],
        "Educational Renal Histology Reference",
    ),
}


class HistologyAtlas:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def lookup(self, code: str) -> HistologyEntry | None:
        return HISTOLOGY_ATLAS.get(code.strip().upper())
