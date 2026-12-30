"""DESI∞ INFINITY SYSTEM V6.2.0 — Directed tension/contradiction graph."""

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class ContradictionGraph:
    edges: List[Tuple[str, str, str]] = field(default_factory=list)

    def link(self, claim_a: str, claim_b: str, relation: str = "CONTRADICTS") -> None:
        self.edges.append((claim_a, claim_b, relation))

    def neighbors(self, claim_id: str) -> Dict[str, List[str]]:
        out: Dict[str, List[str]] = {"supports": [], "contradicts": []}
        for a, b, rel in self.edges:
            if a == claim_id:
                bucket = "supports" if rel.upper() == "SUPPORTS" else "contradicts"
                out[bucket].append(b)
            elif b == claim_id:
                bucket = "supports" if rel.upper() == "SUPPORTS" else "contradicts"
                out[bucket].append(a)
        return out
