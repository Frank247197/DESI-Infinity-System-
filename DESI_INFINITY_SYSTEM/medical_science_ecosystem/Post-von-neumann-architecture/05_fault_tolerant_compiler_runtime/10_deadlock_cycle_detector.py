"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Detects simple directed wait-for cycles in distributed job graphs.
"""

from typing import Dict, List


def has_wait_cycle(edges: Dict[str, List[str]]) -> bool:
    visited = set()
    stack = set()

    def dfs(node: str) -> bool:
        visited.add(node)
        stack.add(node)
        for nxt in edges.get(node, []):
            if nxt not in visited and dfs(nxt):
                return True
            if nxt in stack:
                return True
        stack.remove(node)
        return False

    return any(n not in visited and dfs(n) for n in edges)
