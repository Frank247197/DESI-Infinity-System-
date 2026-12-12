"""ATLAS UKRC - Semantic Search (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Document:
    doc_id: str
    text: str

class SemanticSearch:
    def __init__(self) -> None:
        self.documents: List[Document] = []

    def index(self, doc: Document) -> None:
        self.documents.append(doc)

    def search(self, query: str) -> List[str]:
        # Simulated semantic search (In production, use Vector DB + embeddings)
        query_words = set(query.lower().split())
        results = []
        for doc in self.documents:
            doc_words = set(doc.text.lower().split())
            if query_words.intersection(doc_words):
                results.append(doc.doc_id)
        return results

def self_test() -> bool:
    search = SemanticSearch()
    search.index(Document("D1", "The mitochondria is the powerhouse of the cell"))
    search.index(Document("D2", "Quantum entanglement and particle physics"))
    
    assert "D1" in search.search("powerhouse cell")
    assert "D2" in search.search("quantum physics")
    print("semantic_search: OK")
    return True

if __name__ == "__main__": self_test()
