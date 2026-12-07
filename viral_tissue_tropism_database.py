"""DESI Infinity System - Viral Tissue Tropism Database (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class TropismRecord:
    tropism_id: str
    virus_id: str
    tissue_type: str
    receptor: str
    is_primary_target: bool = False

    def __post_init__(self) -> None:
        if not self.tropism_id or not self.virus_id:
            raise ValueError("IDs required")

class TissueTropismDatabase:
    def __init__(self) -> None:
        self._records: Dict[str, TropismRecord] = {}

    def add(self, record: TropismRecord) -> None:
        if record.tropism_id in self._records:
            raise ValueError(f"duplicate tropism_id: {record.tropism_id}")
        self._records[record.tropism_id] = record

    def by_virus(self, virus_id: str) -> List[TropismRecord]:
        return [r for r in self._records.values() if r.virus_id == virus_id]

    def primary_targets(self, virus_id: str) -> List[TropismRecord]:
        return [r for r in self.by_virus(virus_id) if r.is_primary_target]

    def by_tissue(self, tissue: str) -> List[TropismRecord]:
        return [r for r in self._records.values() if r.tissue_type == tissue]

    def by_receptor(self, receptor: str) -> List[TropismRecord]:
        return [r for r in self._records.values() if r.receptor == receptor]

def self_test() -> bool:
    db = TissueTropismDatabase()
    db.add(TropismRecord("T1", "VS_sars2", "respiratory_epithelium", "ACE2", True))
    db.add(TropismRecord("T2", "VS_sars2", "intestinal_epithelium", "ACE2", False))
    db.add(TropismRecord("T3", "VS_hiv1", "CD4_T_cell", "CD4", True))
    
    assert len(db.by_virus("VS_sars2")) == 2
    assert len(db.primary_targets("VS_sars2")) == 1
    assert len(db.by_tissue("intestinal_epithelium")) == 1
    assert len(db.by_receptor("ACE2")) == 2
    print("viral_tissue_tropism_database: OK")
    return True

if __name__ == "__main__":
    self_test()
