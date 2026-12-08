"""DESI Infinity System - Ear Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TympanicMembrane:
    perforation_size_pct: float
    has_cholesteatoma: bool

    def recommend_surgery(self) -> str:
        if self.has_cholesteatoma:
            return "URGENT: Tympanomastoidectomy to remove cholesteatoma."
        if self.perforation_size_pct > 25.0:
            return "SURGERY: Tympanoplasty indicated for closure."
        return "CONSERVATIVE: Monitor for spontaneous healing."

def self_test() -> bool:
    assert "Tympanomastoidectomy" in TympanicMembrane(10, True).recommend_surgery()
    assert "Tympanoplasty" in TympanicMembrane(30, False).recommend_surgery()
    print("ear_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
