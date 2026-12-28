"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS.

Circuit-breaker and fallback selector for unstable compute nodes.
"""

from typing import Dict


def evaluate_node_guard(node_id: str, failure_count: int, max_failures: int = 3) -> Dict[str, object]:
    tripped = failure_count >= max_failures
    return {
        "node_id": node_id,
        "failure_count": failure_count,
        "circuit_open": tripped,
        "action": "REROUTE" if tripped else "KEEP_ACTIVE",
    }
