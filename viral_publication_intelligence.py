"""DESI Infinity System - Viral Publication Intelligence (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Publication:
    pub_id: str
    virus_id: str
    title: str
    journal: str
    year: int
    citation_count: int
    is_peer_reviewed: bool = True

    def __post_init__(self) -> None:
        if not self.pub_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.year < 1900 or self.year > 2100:
            raise ValueError("Invalid year")
        if self.citation_count < 0:
            raise ValueError("Citations cannot be negative")

class PublicationIntelligence:
    def __init__(self) -> None:
        self._pubs: Dict[str, Publication] = {}

    def add(self, pub: Publication) -> None:
        if pub.pub_id in self._pubs:
            raise ValueError(f"duplicate pub_id: {pub.pub_id}")
        self._pubs[pub.pub_id] = pub

    def highly_cited(self, min_citations: int = 100) -> List[Publication]:
        return [p for p in self._pubs.values() if p.citation_count >= min_citations]

    def by_year(self, year: int) -> List[Publication]:
        return [p for p in self._pubs.values() if p.year == year]

    def preprints(self) -> List[Publication]:
        return [p for p in self._pubs.values() if not p.is_peer_reviewed]

def self_test() -> bool:
    intel = PublicationIntelligence()
    intel.add(Publication("P1", "VS_sars2", "Structural basis of Spike", "Science", 2020, 1500, True))
    intel.add(Publication("P2", "VS_sars2", "Early outbreak report", "medRxiv", 2020, 50, False))
    
    assert len(intel.highly_cited(100)) == 1
    assert len(intel.by_year(2020)) == 2
    assert len(intel.preprints()) == 1
    print("viral_publication_intelligence: OK")
    return True

if __name__ == "__main__":
    self_test()
