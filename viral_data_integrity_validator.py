"""DESI Infinity System - Viral Data Integrity Validator (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class DataClaim:
    claim_id: str
    virus_id: str
    attribute: str # e.g., "genome_length", "r0"
    value: float
    source: str

class DataIntegrityValidator:
    def __init__(self) -> None:
        self._claims: List[DataClaim] = []

    def add(self, claim: DataClaim) -> None:
        self._claims.append(claim)

    def find_contradictions(self, virus_id: str, attribute: str, tolerance_pct: float = 0.1) -> List[str]:
        """Finds claims for the same attribute that differ by more than tolerance_pct."""
        relevant = [c for c in self._claims if c.virus_id == virus_id and c.attribute == attribute]
        if len(relevant) < 2:
            return []
            
        issues = []
        for i in range(len(relevant)):
            for j in range(i+1, len(relevant)):
                v1, v2 = relevant[i].value, relevant[j].value
                if v1 == 0 and v2 == 0: continue
                
                # Calculate percentage difference
                diff_pct = abs(v1 - v2) / max(abs(v1), abs(v2))
                if diff_pct > tolerance_pct:
                    issues.append(f"Contradiction: {relevant[i].source} says {v1}, {relevant[j].source} says {v2}")
        return issues

def self_test() -> bool:
    validator = DataIntegrityValidator()
    validator.add(DataClaim("C1", "VS_sars2", "r0", 3.5, "Study A"))
    validator.add(DataClaim("C2", "VS_sars2", "r0", 3.6, "Study B")) # Within tolerance
    validator.add(DataClaim("C3", "VS_sars2", "r0", 6.0, "Study C")) # Contradiction
    
    issues = validator.find_contradictions("VS_sars2", "r0", 0.1)
    assert len(issues) == 2 # C1 vs C3, C2 vs C3
    assert "Study C" in issues[0]
    print("viral_data_integrity_validator: OK")
    return True

if __name__ == "__main__":
    self_test()
