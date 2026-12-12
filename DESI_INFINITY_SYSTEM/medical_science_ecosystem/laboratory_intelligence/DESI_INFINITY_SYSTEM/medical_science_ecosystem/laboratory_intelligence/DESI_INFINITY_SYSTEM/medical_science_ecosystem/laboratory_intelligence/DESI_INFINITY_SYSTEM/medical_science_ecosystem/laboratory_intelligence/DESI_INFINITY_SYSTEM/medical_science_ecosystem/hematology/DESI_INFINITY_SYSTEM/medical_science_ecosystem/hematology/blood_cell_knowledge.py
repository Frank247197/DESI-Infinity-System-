from dataclasses import dataclass


@dataclass(frozen=True)
class CellMorphologyEntry:
    cell_type: str
    lineage: str
    key_features: list[str]
    educational_notes: str
    source_ref: str


MORPHOLOGY_CATALOG: dict[str, CellMorphologyEntry] = {
    "normocytic_rbc": CellMorphologyEntry(
        "Normocytic Erythrocyte",
        "erythroid",
        ["~7-8 um diameter", "biconcave disc", "central pallor ~1/3 diameter"],
        "Baseline red cell morphology for educational comparison against microcytic or macrocytic smears.",
        "ICSH / CellAtlas Reference",
    ),
    "neutrophil_seg": CellMorphologyEntry(
        "Segmented Neutrophil",
        "myeloid",
        ["3-5 nuclear lobes connected by thin strands", "fine lilac/pink cytoplasmic granules"],
        "Primary granulocyte studied in differential counts and left-shift educational exercises.",
        "ASCP Hematology Reference",
    ),
    "lymphocyte_small": CellMorphologyEntry(
        "Small Lymphocyte",
        "lymphoid",
        ["round to slightly indented dense chromatin nucleus", "scant sky-blue rim of cytoplasm"],
        "Core adaptive immune cell taught in peripheral blood smear morphology drills.",
        "ASCP Hematology Reference",
    ),
}


class BloodCellKnowledge:
    def __init__(self):
        self.version = "V6.2.0"
        self.catalog = MORPHOLOGY_CATALOG

    def lookup(self, cell_key: str) -> CellMorphologyEntry | None:
        return self.catalog.get(cell_key.strip().lower())
