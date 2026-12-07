"""DESI Infinity System - Bone Reconstruction Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BoneDefect:
    size_cm: float
    is_infected: bool

    def select_graft(self) -> str:
        if self.is_infected:
            return "STAGED: Antibiotic spacer first, then Masquelet technique."
        if self.size_cm > 5.0:
            return "GRAFT: Vascularized fibula free flap (large defect)."
        return "GRAFT: Autologous bone graft (iliac crest)."

def self_test() -> bool:
    assert "Masquelet" in BoneDefect(2.0, True).select_graft()
    assert "fibula" in BoneDefect(6.0, False).select_graft()
    print("bone_reconstruction_research: OK")
    return True

if __name__ == "__main__": self_test()
