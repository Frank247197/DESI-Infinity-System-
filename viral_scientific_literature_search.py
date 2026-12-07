"""DESI Infinity System - Viral Scientific Literature Search (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List, Set

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class IndexedDoc:
    doc_id: str
    title: str
    abstract: str
    keywords: List[str] = field(default_factory=list)

class LiteratureSearch:
    def __init__(self) -> None:
        self._docs: Dict[str, IndexedDoc] = {}
        self._index: Dict[str, Set[str]] = {}

    def index_document(self, doc: IndexedDoc) -> None:
        if doc.doc_id in self._docs:
            raise ValueError(f"duplicate doc_id: {doc.doc_id}")
        self._docs[doc.doc_id] = doc
        
        text = f"{doc.title} {doc.abstract} {' '.join(doc.keywords)}".lower()
        tokens = set(text.replace(",", "").replace(".", "").split())
        
        for token in tokens:
            self._index.setdefault(token, set()).add(doc.doc_id)

    def search(self, query: str) -> List[IndexedDoc]:
        tokens = query.lower().split()
        if not tokens:
            return []
            
        # Start with the first token's matches, then intersect
        results: Set[str] = set(self._index.get(tokens[0], set()))
        for token in tokens[1:]:
            results &= self._index.get(token, set())
            if not results:
                break
                
        return [self._docs[doc_id] for doc_id in results]

def self_test() -> bool:
    search = LiteratureSearch()
    search.index_document(IndexedDoc("D1", "SARS-CoV-2 Spike", "The spike protein binds ACE2", ["COVID19", "spike"]))
    search.index_document(IndexedDoc("D2", "Influenza HA", "Hemagglutinin binds sialic acid", ["flu", "HA"]))
    
    results = search.search("spike")
    assert len(results) == 1 and results[0].doc_id == "D1"
    
    results2 = search.search("binds ACE2")
    assert len(results2) == 1 and results2[0].doc_id == "D1"
    
    assert len(search.search("unknown")) == 0
    print("viral_scientific_literature_search: OK")
    return True

if __name__ == "__main__":
    self_test()
