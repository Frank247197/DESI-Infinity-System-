"""DESI Infinity System - Surgical Research Citation Manager (v6.2.0).

When ATLAS gives advice to a user, it must cite its sources. This tracks 
exactly where the AI got its information.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class Citation:
    source_id: str
    doi: str
    title: str
    authors: str

class CitationManager:
    def __init__(self) -> None:
        self._citations: Dict[str, Citation] = {}

    def add_citation(self, citation: Citation) -> None:
        self._citations[citation.source_id] = citation

    def generate_bibliography(self, source_ids: List[str]) -> List[str]:
        """Generates a formatted list of citations for the AI's report."""
        formatted = []
        for sid in source_ids:
            if sid in self._citations:
                c = self._citations[sid]
                formatted.append(f"{c.authors} ({c.title}). DOI: {c.doi}")
            else:
                formatted.append(f"Unknown Source ID: {sid}")
        return formatted

def self_test() -> bool:
    mgr = CitationManager()
    mgr.add_citation(Citation("SRC1", "10.1056/NEJMoa2034577", "Safety and Efficacy of the BNT162b2 mRNA Covid-19 Vaccine", "Polack et al."))
    
    bib = mgr.generate_bibliography(["SRC1", "SRC_UNKNOWN"])
    assert len(bib) == 2
    assert "Polack" in bib[0]
    assert "Unknown" in bib[1]
    print("surgical_research_citation_manager: OK")
    return True

if __name__ == "__main__":
    self_test()
