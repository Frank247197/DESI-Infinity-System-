"""ATLAS Search Engine - Inverted Index (v6.2.0).

Maps keywords to the documents they appear in for lightning-fast search.
"""
from dataclasses import dataclass, field
from typing import Dict, Set
VERSION = "6.2.0"

class InvertedIndex:
    def __init__(self) -> None:
        # Maps a keyword to a set of document IDs
        self.index: Dict[str, Set[str]] = {}

    def add_document(self, doc_id: str, text: str) -> str:
        words = set(text.lower().split())
        for word in words:
            # Strip punctuation
            clean_word = "".join(c for c in word if c.isalnum())
            if clean_word:
                if clean_word not in self.index:
                    self.index[clean_word] = set()
                self.index[clean_word].add(doc_id)
        return f"INDEXED: Document {doc_id} with {len(words)} words."

    def search(self, query: str) -> Set[str]:
        query_words = query.lower().split()
        if not query_words:
            return set()
            
        # Start with the first word's documents, then intersect
        results = self.index.get(query_words[0], set()).copy()
        for word in query_words[1:]:
            results = results.intersection(self.index.get(word, set()))
            
        return results

def self_test() -> bool:
    indexer = InvertedIndex()
    indexer.add_document("D1", "The quick brown fox")
    indexer.add_document("D2", "The lazy brown dog")
    indexer.add_document("D3", "Quantum physics")
    
    assert indexer.search("brown") == {"D1", "D2"}
    assert indexer.search("quick brown") == {"D1"}
    assert len(indexer.search("physics")) == 1
    print("inverted_index: OK")
    return True

if __name__ == "__main__": self_test()
