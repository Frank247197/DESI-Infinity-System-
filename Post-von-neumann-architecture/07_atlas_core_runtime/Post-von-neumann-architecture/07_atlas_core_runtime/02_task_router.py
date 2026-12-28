"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Routes general compute tasks across hybrid, quantum, and neuromorphic nodes.
"""

from typing import Dict


def route_task(task_id: str, workload_type: str, latency_sensitive: bool = False) -> Dict[str, object]:
    kind = workload_type.strip().lower()
    if latency_sensitive or kind == "spiking":
        target = "neuromorphic_core"
    elif kind in ("variational", "annealing", "optimization"):
        target = "hybrid_qpu"
    else:
        target = "reversible_fabric"
    return {"task_id": task_id, "target": target, "engine": "ATLAS"}
