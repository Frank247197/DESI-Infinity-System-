"""ATLAS UKRC - Graph RAG (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

class GraphRAG:
    def __init__(self) -> None:
        self.graph: Dict[str, List[str]] = {}

    def add_relationship(self, entity: str, related_entity: str) -> None:
        if entity not in self.graph:
            self.graph[entity] = []
        self.graph[entity].append(related_entity)

    def retrieve_context(self, entity: str) -> str:
        if entity in self.graph:
            return f"Related to {entity}: {', '.join(self.graph[entity])}"
        return f"No graph data for {entity}."

def self_test() -> bool:
    rag = GraphRAG()
    rag.add_relationship("Protein Structure", "Biological Function")
    rag.add_relationship("Biological Function", "Molecular Biology")
    
    assert "Biological Function" in rag.retrieve_context("Protein Structure")
    print("graph_rag: OK")
    return True

if __name__ == "__main__": self_test()
