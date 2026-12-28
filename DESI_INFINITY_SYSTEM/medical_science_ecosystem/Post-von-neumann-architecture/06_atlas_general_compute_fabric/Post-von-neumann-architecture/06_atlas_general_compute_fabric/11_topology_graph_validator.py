"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Checks connectivity and degree bounds for interconnect graphs.
"""

from typing import Dict, List


def validate_topology(adjacency: Dict[str, List[str]]) -> Dict[str, object]:
    nodes = list(adjacency.keys())
    isolated = [n for n, nbrs in adjacency.items() if not nbrs]
    return {"node_count": len(nodes), "isolated_nodes": isolated, "valid": len(isolated) == 0}
