"""DESI Infinity System - ATLAS PageRank Algorithm (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class WebGraph:
    # Maps a page to the list of pages it links to
    links: Dict[str, List[str]]

class PageRankCalculator:
    def calculate_rank(self, graph: WebGraph, iterations: int = 10, d: float = 0.85) -> Dict[str, float]:
        nodes = list(graph.links.keys())
        num_nodes = len(nodes)
        if num_nodes == 0:
            return {}
            
        ranks = {node: 1.0 / num_nodes for node in nodes}
        
        for _ in range(iterations):
            new_ranks = {}
            for node in nodes:
                incoming_rank = 0.0
                for potential_parent, targets in graph.links.items():
                    if node in targets:
                        incoming_rank += ranks[potential_parent] / len(targets)
                        
                new_ranks[node] = (1 - d) / num_nodes + d * incoming_rank
            ranks = new_ranks
            
        return {k: round(v, 4) for k, v in ranks.items()}

def self_test() -> bool:
    graph = WebGraph(links={
        "A": ["B", "C"],
        "B": ["C"],
        "C": ["A"]
    })
    
    calc = PageRankCalculator()
    ranks = calc.calculate_rank(graph)
    
    # C has the most incoming links from A and B, so it should have the highest rank
    assert ranks["C"] > ranks["B"]
    print("atlas_page_rank_algorithm: OK")
    return True

if __name__ == "__main__": self_test()
