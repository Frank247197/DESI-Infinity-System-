"""DESI Infinity System - ATLAS Graph RAG Engine (v6.2.0)."""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class KnowledgeNode:
    node_id: str
    data: Dict[str, str]
    edges: List[str]

class GraphRAGEngine:
    def __init__(self) -> None:
        self.graph: Dict[str, KnowledgeNode] = {}

    def add_node(self, node: KnowledgeNode) -> None:
        self.graph[node.node_id] = node

    def retrieve_context(self, start_node_id: str, depth: int = 1) -> List[Dict[str, str]]:
        """Traverses the knowledge graph to find connected facts for the AI."""
        if start_node_id not in self.graph:
            return []
            
        results = [self.graph[start_node_id].data]
        current_level = [start_node_id]
        
        for _ in range(depth):
            next_level = []
            for node_id in current_level:
                if node_id in self.graph:
                    for edge in self.graph[node_id].edges:
                        if edge in self.graph and self.graph[edge].data not in results:
                            results.append(self.graph[edge].data)
                            next_level.append(edge)
            current_level = next_level
            
        return results

def self_test() -> bool:
    rag = GraphRAGEngine()
    rag.add_node(KnowledgeNode("n1", {"type": "disease", "name": "Diabetes"}, ["n2"]))
    rag.add_node(KnowledgeNode("n2", {"type": "drug", "name": "Metformin"}, ["n3"]))
    rag.add_node(KnowledgeNode("n3", {"type": "pathway", "name": "AMPK"}, []))
    
    context = rag.retrieve_context("n1", depth=2)
    assert len(context) == 3
    assert context[1]["name"] == "Metformin"
    print("atlas_graph_rag_engine: OK")
    return True

if __name__ == "__main__": self_test()
