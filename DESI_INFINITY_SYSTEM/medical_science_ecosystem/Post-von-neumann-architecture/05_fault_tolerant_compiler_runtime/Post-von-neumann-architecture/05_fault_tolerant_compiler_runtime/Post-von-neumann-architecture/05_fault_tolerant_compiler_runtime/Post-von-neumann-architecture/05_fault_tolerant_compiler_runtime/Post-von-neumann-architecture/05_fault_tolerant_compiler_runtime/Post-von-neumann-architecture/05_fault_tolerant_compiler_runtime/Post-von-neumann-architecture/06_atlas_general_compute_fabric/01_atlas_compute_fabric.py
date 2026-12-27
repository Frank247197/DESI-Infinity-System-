"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

General hardware-agnostic compute fabric registry for ATLAS workloads.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AtlasComputeFabric:
    system: str = "DESI∞ INFINITY SYSTEM"
    version: str = "V6.2.0"
    intelligence: str = "ATLAS Medical Intelligence"
    nodes: Dict[str, str] = field(default_factory=dict)

    def register_node(self, node_id: str, architecture: str) -> None:
        self.nodes[node_id] = architecture

    def list_nodes(self) -> List[str]:
        return sorted(self.nodes.keys())
