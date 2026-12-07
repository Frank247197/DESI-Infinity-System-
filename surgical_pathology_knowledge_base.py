"""DESI Infinity System - Surgical Pathology Knowledge Base (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class PathologyRecord:
    pathology_id: str
    name: str
    icd_10_code: str
    is_malignant: bool
    common_locations: List[str]

class PathologyKnowledgeBase:
    def __init__(self) -> None:
        self._records: Dict[str, PathologyRecord] = {}

    def add_pathology(self, record: PathologyRecord) -> None:
        if record.pathology_id in self._records:
            raise ValueError(f"duplicate pathology_id: {record.pathology_id}")
        self._records[record.pathology_id] = record

    def get_malignant_pathologies(self) -> List[PathologyRecord]:
        return [r for r in self._records.values() if r.is_malignant]

    def by_icd10(self, code: str) -> PathologyRecord:
        for r in self._records.values():
            if r.icd_10_code == code:
                return r
        raise ValueError(f"ICD-10 code {code} not found")

def self_test() -> bool:
    path = PathologyKnowledgeBase()
    path.add_pathology(PathologyRecord("P1", "Glioblastoma", "C71.9", True, ["Brain"]))
    path.add_pathology(PathologyRecord("P2", "Meningioma", "D32.0", False, ["Meninges"]))
    
    assert len(path.get_malignant_pathologies()) == 1
    assert path.by_icd10("C71.9").name == "Glioblastoma"
    print("surgical_pathology_knowledge_base: OK")
    return True

if __name__ == "__main__":
    self_test()
