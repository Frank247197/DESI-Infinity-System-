"""DESI Infinity System - Peritoneal Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class PeritonealCarcinomatosis:
    pci_score: int # Peritoneal Cancer Index (0-39)
    tumor_origin: str

    def check_hipec_candidacy(self) -> str:
        if self.pci_score > 20:
            return "INELIGIBLE: Extensive disease (PCI > 20). Too high risk for HIPEC."
        if self.tumor_origin.lower() in ("appendiceal", "colorectal"):
            return "ELIGIBLE: Cytoreductive surgery (CRS) + HIPEC indicated."
        return "CASE-BY-CASE: HIPEC has variable efficacy for this primary tumor."

def self_test() -> bool:
    assert "ELIGIBLE" in PeritonealCarcinomatosis(15, "appendiceal").check_hipec_candidacy()
    assert "INELIGIBLE" in PeritonealCarcinomatosis(25, "colorectal").check_hipec_candidacy()
    print("peritoneal_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
