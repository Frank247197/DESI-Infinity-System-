"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Matches workload feature requirements to registered ATLAS nodes.
"""

from typing import Dict, Iterable, List


def select_capable_nodes(registry: Dict[str, Iterable[str]], required_caps: Iterable[str]) -> List[str]:
    needed = set(required_caps)
    return sorted(node for node, caps in registry.items() if needed.issubset(set(caps)))
