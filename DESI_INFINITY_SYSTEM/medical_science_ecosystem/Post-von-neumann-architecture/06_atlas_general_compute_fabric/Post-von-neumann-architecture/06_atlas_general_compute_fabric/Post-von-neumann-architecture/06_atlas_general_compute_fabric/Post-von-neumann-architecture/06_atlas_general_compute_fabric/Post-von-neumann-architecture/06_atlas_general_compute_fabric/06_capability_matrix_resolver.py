"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Matches required precision, sparsity, and fault-tolerance tags to available nodes.
"""

from typing import Dict, Iterable, List


def match_nodes(node_caps: Dict[str, Iterable[str]], required: Iterable[str]) -> List[str]:
    req = set(required)
    return sorted(nid for nid, caps in node_caps.items() if req.issubset(set(caps)))
