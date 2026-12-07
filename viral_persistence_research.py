"""DESI Infinity System - Viral Persistence Research (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PersistenceRecord:
    record_id: str
    virus_id: str
    host_cell_type: str
    persistence_site: str
    mechanism: str
    is_reservoir: bool = False

    def __post_init__(self) -> None:
        if not self.record_id or not self.virus_id:
            raise ValueError("IDs required")
        if not self.host_cell_type or not self.persistence_site:
            raise ValueError("Cell type and site required")

class PersistenceResearch:
    def __init__(self) -> None:
        self._records: Dict[str, PersistenceRecord] = {}

    def add(self, record: PersistenceRecord) -> None:
        if record.record_id in self._records:
            raise ValueError(f"duplicate record_id: {record.record_id}")
        self._records[record.record_id] = record

    def by_virus(self, virus_id: str) -> List[PersistenceRecord]:
        return [r for r in self._records.values() if r.virus_id == virus_id]

    def get_reservoirs(self, virus_id: str) -> List[PersistenceRecord]:
        return [r for r in self.by_virus(virus_id) if r.is_reservoir]

    def by_site(self, site: str) -> List[PersistenceRecord]:
        return [r for r in self._records.values() if r.persistence_site == site]

def self_test() -> bool:
    research = PersistenceResearch()
    research.add(PersistenceRecord("PR1", "VS_hiv1", "CD4_T_cell", "lymph_node", "latent_integration", True))
    research.add(PersistenceRecord("PR2", "VS_hiv1", "macrophage", "brain", "low_level_replication", True))
    research.add(PersistenceRecord("PR3", "VS_sars2", "enterocyte", "gut", "unknown", False))
    
    assert len(research.by_virus("VS_hiv1")) == 2
    assert len(research.get_reservoirs("VS_hiv1")) == 2
    assert len(research.by_site("gut")) == 1
    print("viral_persistence_research: OK")
    return True

if __name__ == "__main__":
    self_test()
