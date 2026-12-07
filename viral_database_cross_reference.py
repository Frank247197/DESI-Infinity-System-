"""DESI Infinity System - Viral Database Cross Reference (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

DATABASES = ("NCBI_Taxonomy", "UniProt", "PDB", "GISAID", "GenBank", "RefSeq")

@dataclass
class CrossReference:
    ref_id: str
    virus_id: str
    database: str
    accession: str
    url: str = ""

    def __post_init__(self) -> None:
        if not self.ref_id or not self.virus_id or not self.accession:
            raise ValueError("ref_id, virus_id, and accession required")
        if self.database not in DATABASES:
            raise ValueError(f"Invalid database: {self.database}")

class CrossReferenceEngine:
    def __init__(self) -> None:
        self._refs: Dict[str, CrossReference] = {}

    def add(self, ref: CrossReference) -> None:
        if ref.ref_id in self._refs:
            raise ValueError(f"duplicate ref_id: {ref.ref_id}")
        self._refs[ref.ref_id] = ref

    def by_virus(self, virus_id: str) -> List[CrossReference]:
        return [r for r in self._refs.values() if r.virus_id == virus_id]

    def by_database(self, database: str) -> List[CrossReference]:
        if database not in DATABASES:
            raise ValueError(f"Invalid database: {database}")
        return [r for r in self._refs.values() if r.database == database]

    def resolve(self, database: str, accession: str) -> str:
        for r in self._refs.values():
            if r.database == database and r.accession == accession:
                return r.virus_id
        raise ValueError(f"Accession {accession} not found in {database}")

def self_test() -> bool:
    engine = CrossReferenceEngine()
    engine.add(CrossReference("R1", "VS_sars2", "NCBI_Taxonomy", "2697049"))
    engine.add(CrossReference("R2", "VS_sars2", "UniProt", "P0DTC2")) # Spike
    
    assert len(engine.by_virus("VS_sars2")) == 2
    assert len(engine.by_database("UniProt")) == 1
    assert engine.resolve("NCBI_Taxonomy", "2697049") == "VS_sars2"
    print("viral_database_cross_reference: OK")
    return True

if __name__ == "__main__":
    self_test()
