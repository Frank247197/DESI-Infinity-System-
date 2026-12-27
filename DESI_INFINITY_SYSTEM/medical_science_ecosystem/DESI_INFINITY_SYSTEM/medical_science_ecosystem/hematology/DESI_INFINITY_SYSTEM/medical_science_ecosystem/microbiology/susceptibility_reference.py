from dataclasses import dataclass


@dataclass(frozen=True)
class SusceptibilityEntry:
    agent_class: str
    target_scope: str
    reference_note: str


SUSCEPTIBILITY_ENTRIES: dict[str, SusceptibilityEntry] = {
    "BETA_LACTAM_CLASS": SusceptibilityEntry(
        "Beta-lactam class overview",
        "Cell wall synthesis inhibitors (educational taxonomy)",
        "Reference entry for educational microbiology study; not treatment guidance.",
    ),
    "GLYCOPEPTIDE_CLASS": SusceptibilityEntry(
        "Glycopeptide class overview",
        "Peptidoglycan cross-linking inhibitors (educational taxonomy)",
        "Reference entry for educational microbiology study; not treatment guidance.",
    ),
}


class SusceptibilityReference:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_entry(self, key: str) -> SusceptibilityEntry | None:
        return SUSCEPTIBILITY_ENTRIES.get(key.strip().upper())
