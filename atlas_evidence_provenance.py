"""DESI Infinity System - ATLAS Evidence Provenance (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class EvidenceSource:
    source_type: str # PubMed, GISAID, Clinical Trial
    doi_or_id: str
    year: int

    def is_current(self, current_year: int = 2024) -> str:
        if current_year - self.year > 5:
            return "OUTDATED: Evidence older than 5 years. Look for newer research."
        return "CURRENT: Evidence is up-to-date."

def self_test() -> bool:
    assert "OUTDATED" in EvidenceSource("PubMed", "10.1/a", 2010).is_current()
    assert "CURRENT" in EvidenceSource("PubMed", "10.1/b", 2023).is_current()
    print("atlas_evidence_provenance: OK")
    return True

if __name__ == "__main__": self_test()
