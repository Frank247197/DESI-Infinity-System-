"""DESI Infinity System - Surgical Literature Retrieval (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ResearchPaper:
    doi: str
    title: str
    publication_year: int
    citations: int
    is_preprint: bool

class LiteratureRetrieval:
    def __init__(self) -> None:
        self._indexed_papers: Dict[str, ResearchPaper] = {}

    def index_paper(self, paper: ResearchPaper) -> None:
        if not paper.doi or not paper.title:
            raise ValueError("DOI and Title required")
        self._indexed_papers[paper.doi] = paper

    def search_latest(self, keyword: str, min_year: int = 2023) -> List[ResearchPaper]:
        """Simulates fetching latest research, filtering out old or non-peer-reviewed data."""
        # In a real system, this would call the PubMed API
        results = [
            p for p in self._indexed_papers.values() 
            if keyword.lower() in p.title.lower() 
            and p.publication_year >= min_year 
            and not p.is_preprint
        ]
        return sorted(results, key=lambda x: x.citations, reverse=True)

def self_test() -> bool:
    lit = LiteratureRetrieval()
    lit.index_paper(ResearchPaper("10.1/a", "Robotic Surgery in 2024", 2024, 150, False))
    lit.index_paper(ResearchPaper("10.1/b", "Old Robotic Surgery", 2015, 500, False))
    lit.index_paper(ResearchPaper("10.1/c", "Unreviewed Robotic Preprint", 2024, 10, True))
    
    results = lit.search_latest("Robotic Surgery", min_year=2023)
    assert len(results) == 1
    assert results[0].doi == "10.1/a" # Filters out old and preprint
    print("surgical_literature_retrieval: OK")
    return True

if __name__ == "__main__":
    self_test()
