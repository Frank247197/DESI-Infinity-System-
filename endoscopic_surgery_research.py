"""DESI Infinity System - Endoscopic Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class EndoscopicResection:
    lesion_size_mm: float
    has_submucosal_invasion: bool

    def recommend_technique(self) -> str:
        if self.has_submucosal_invasion:
            return "SURGERY: ESD (Endoscopic Submucosal Dissection) or surgical resection."
        if self.lesion_size_mm > 20.0:
            return "SURGERY: EMR (Endoscopic Mucosal Resection) in piecemeal."
        return "SURGERY: Standard polypectomy."

def self_test() -> bool:
    assert "ESD" in EndoscopicResection(15.0, True).recommend_technique()
    assert "polypectomy" in EndoscopicResection(10.0, False).recommend_technique()
    print("endoscopic_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
