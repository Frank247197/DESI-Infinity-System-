"""DESI Infinity System - ATLAS Inverted Index Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class Document:
    doc_id: str
    text: str

class InvertedIndex:
    def __init__(self) -> None:
        # Maps a keyword to a list of Document IDs
        self.index: Dict[str, List[str]] = {}

    def add_document(self, doc: Document) -> str:
        words = set(doc.text.lower().split())
        
        for word in words:
            # Strip punctuation
            clean_word = word.strip(".,!?")
            if not clean_word:
                continue
                
            if clean_word not in self.index:
                self.index[clean_word] = []
            if doc.doc_id not in self.index[clean_word]:
                self.index[clean_word].append(doc.doc_id)
                
        return f"INDEXED: Document {doc.doc_id} with {len(words)} words."

    def search_keyword(self, keyword: str) -> List[str]:
        return self.index.get(keyword.lower(), [])

def self_test() -> bool:
    indexer = InvertedIndex()
    indexer.add_document(Document("D1", "The quick brown fox jumps."))
    indexer.add_document(Document("D2", "The lazy dog sleeps."))
    
    assert "D1" in indexer.search_keyword("fox")
    assert "D2" in indexer.search_keyword("dog")
    assert len(indexer.search_keyword("the")) == 2
    print("atlas_inverted_index_engine: OK")
    return True

if __name__ == "__main__": self_test()
