"""DESI∞ INFINITY SYSTEM V6.2.0 — Measures true upstream independence in citations."""

from typing import Dict, Iterable, List, Tuple


def compute_effective_independence(edges: Iterable[Tuple[str, str]], roots: Iterable[str]) -> Dict[str, object]:
    edge_list = list(edges)
    root_set = {r.strip().lower() for r in roots if r.strip()}
    derived_from_root = sum(1 for _, upstream in edge_list if upstream.strip().lower() in root_set)
    total = max(1, len(edge_list))
    syndication_ratio = derived_from_root / total
    return {
        "edge_count": len(edge_list),
        "root_derived_edges": derived_from_root,
        "syndication_ratio": round(syndication_ratio, 4),
        "independent_corroboration": syndication_ratio < 0.5 and len(edge_list) >= 2,
    }
