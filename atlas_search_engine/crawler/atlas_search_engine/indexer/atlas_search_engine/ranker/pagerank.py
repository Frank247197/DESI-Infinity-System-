"""ATLAS Search Engine - PageRank Algorithm (v6.2.0).

Calculates the importance of a webpage based on inbound links.
"""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

class PageRank:
    def __init__(self, damping_factor: float = 0.85) -> None:
        self.d = damping_factor

    def calculate(self, graph: Dict[str, List[str]], iterations: int = 10) -> Dict[str, float]:
        # graph: {'A': ['B', 'C'], 'B': ['C'], 'C': ['A']}
        nodes = list(graph.keys())
        num_nodes = len(nodes)
        if num_nodes == 0:
            return {}
            
        ranks = {node: 1.0 / num_nodes for node in nodes}
        
        for _ in range(iterations):
            new_ranks = {}
            for node in nodes:
                inbound_rank = 0.0
                for potential_parent, targets in graph.items():
                    if node in targets:
                        inbound_rank += ranks[potential_parent] / len(targets)
                        
                new_ranks[node] = (1 - self.d) / num_nodes + self.d * inbound_rank
            ranks = new_ranks
            
        return {k: round(v, 4) for k, v in ranks.items()}

def self_test() -> bool:
    pr = PageRank()
    # C has the most inbound links, so it should rank highest
    graph = {
        "A": ["B", "C"],
        "B": ["C"],
        "C": ["A"]
    }
    
    ranks = pr.calculate(graph)
    assert ranks["C"] > ranks["B"]
    assert ranks["A"] > 0
    print("pagerank: OK")
    return True

if __name__ == "__main__": self_test()
