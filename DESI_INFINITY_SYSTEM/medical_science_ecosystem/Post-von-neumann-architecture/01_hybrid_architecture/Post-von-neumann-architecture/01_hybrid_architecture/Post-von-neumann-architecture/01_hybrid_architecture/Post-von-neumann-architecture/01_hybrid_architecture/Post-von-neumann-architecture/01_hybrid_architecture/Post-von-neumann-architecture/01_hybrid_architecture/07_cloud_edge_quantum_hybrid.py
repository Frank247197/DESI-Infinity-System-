"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Edge pre-processing with cloud quantum/hybrid dispatch policy.
"""

from typing import Dict


def dispatch_edge_task(task_id: str, payload_kb: float, latency_budget_ms: float) -> Dict[str, object]:
    use_edge = payload_kb > 256.0 or latency_budget_ms < 25.0
    return {
        "task_id": task_id,
        "route": "EDGE_NODE" if use_edge else "CLOUD_HYBRID_QUEUE",
        "payload_kb": payload_kb,
    }
