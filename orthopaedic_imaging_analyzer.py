"""DESI Infinity System - Orthopaedic Imaging Analyzer (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class BoneDensityScan:
    t_score: float

    def diagnose_osteoporosis(self) -> str:
        if self.t_score >= -1.0:
            return "NORMAL: Normal bone density."
        elif self.t_score >= -2.5:
            return "OSTEOPENIA: Increased fracture risk. Monitor and supplement."
        return "OSTEOPOROSIS: High fracture risk. Pharmacotherapy indicated."

def self_test() -> bool:
    assert "NORMAL" in BoneDensityScan(-0.5).diagnose_osteoporosis()
    assert "OSTEOPOROSIS" in BoneDensityScan(-3.0).diagnose_osteoporosis()
    print("orthopaedic_imaging_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
