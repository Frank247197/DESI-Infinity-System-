from dataclasses import dataclass


@dataclass(frozen=True)
class ElectrolyteProfile:
    symbol: str
    name: str
    primary_compartment: str
    physiological_role: str
    source_ref: str


ELECTROLYTES: dict[str, ElectrolyteProfile] = {
    "NA": ElectrolyteProfile("Na+", "Sodium", "Extracellular fluid", "Primary determinant of extracellular osmolality and fluid distribution.", "IFCC / Tietz Clinical Chem"),
    "K": ElectrolyteProfile("K+", "Potassium", "Intracellular fluid", "Critical for resting membrane potential in cardiac, neural, and muscle cells.", "IFCC / Tietz Clinical Chem"),
    "CL": ElectrolyteProfile("Cl-", "Chloride", "Extracellular fluid", "Balances cations and participates in acid-base and renal transport.", "IFCC / Tietz Clinical Chem"),
}


class ElectrolyteKnowledge:
    def __init__(self):
        self.version = "V6.2.0"

    def get_profile(self, symbol: str) -> ElectrolyteProfile | None:
        key = symbol.strip().upper().rstrip("+-")
        return ELECTROLYTES.get(key)
