from dataclasses import dataclass


@dataclass(frozen=True)
class OrganismProfile:
    code: str
    name: str
    group: str
    gram_or_stain_note: str
    source_ref: str


ORGANISMS: dict[str, OrganismProfile] = {
    "STAPH_AUREUS": OrganismProfile(
        "STAPH_AUREUS",
        "Staphylococcus aureus",
        "Gram-positive cocci",
        "Clusters on Gram stain; catalase-positive; coagulase-positive",
        "Educational Microbiology Reference",
    ),
    "ESCH_COLI": OrganismProfile(
        "ESCH_COLI",
        "Escherichia coli",
        "Gram-negative bacilli",
        "Rod-shaped; lactose-fermenting on MacConkey agar",
        "Educational Microbiology Reference",
    ),
}


class MicrobiologyTaxonomy:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_organism(self, code: str) -> OrganismProfile | None:
        return ORGANISMS.get(code.strip().upper())
