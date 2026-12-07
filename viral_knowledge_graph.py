"""DESI Infinity System - Viral Knowledge Graph (v6.2.0)."""
from __future__ import annotations
import logging
from collections import deque
from dataclasses import dataclass, field
from typing import Dict, List, Set

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class GraphNode:
    node_id: str
    node_type: str # e.g., Virus, Protein, Drug, Host_Gene
    properties: Dict[str, str] = field(default_factory=dict)

@dataclass
class GraphEdge:
    source_id: str
    target_id: str
    relation: str # e.g., "binds", "treats", "encodes"

class ViralKnowledgeGraph:
    def __init__(self) -> None:
        self._nodes: Dict[str, GraphNode] = {}
        self._adj: Dict[str, List[GraphEdge]] = {}

    def add_node(self, node: GraphNode) -> None:
        if node.node_id in self._nodes:
            raise ValueError(f"duplicate node_id: {node.node_id}")
        self._nodes[node.node_id] = node
        self._adj[node.node_id] = []

    def add_edge(self, edge: GraphEdge) -> None:
        if edge.source_id not in self._nodes or edge.target_id not in self._nodes:
            raise ValueError("Both nodes must exist before adding an edge")
        self._adj[edge.source_id].append(edge)

    def find_neighbors(self, node_id: str, relation: str = None) -> List[str]:
        if node_id not in self._nodes:
            raise ValueError("Node not found")
        edges = self._adj[node_id]
        if relation:
            edges = [e for e in edges if e.relation == relation]
        return [e.target_id for e in edges]

    def path_exists(self, start_id: str, end_id: str) -> bool:
        """BFS to check if a path exists between two nodes."""
        if start_id not in self._nodes or end_id not in self._nodes:
            return False
        
        visited: Set[str] = {start_id}
        queue = deque([start_id])
        
        while queue:
            current = queue.popleft()
            if current == end_id: return True
            
            for edge in self._adj[current]:
                if edge.target_id not in visited:
                    visited.add(edge.target_id)
                    queue.append(edge.target_id)
        return False

def self_test() -> bool:
    kg = ViralKnowledgeGraph()
    kg.add_node(GraphNode("SARS2", "Virus"))
    kg.add_node(GraphNode("Spike", "Protein"))
    kg.add_node(GraphNode("ACE2", "Host_Gene"))
    kg.add_node(GraphNode("Paxlovid", "Drug"))
    
    kg.add_edge(GraphEdge("SARS2", "Spike", "encodes"))
    kg.add_edge(GraphEdge("Spike", "ACE2", "binds"))
    kg.add_edge(GraphEdge("Paxlovid", "SARS2", "treats"))
    
    assert "Spike" in kg.find_neighbors("SARS2", "encodes")
    assert "ACE2" in kg.find_neighbors("Spike", "binds")
    assert kg.path_exists("Paxlovid", "ACE2") is True
    assert kg.path_exists("ACE2", "Paxlovid") is False # Directed graph
    print("viral_knowledge_graph: OK")
    return True

if __name__ == "__main__":
    self_test()
