"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Classifies general jobs into compute-bound, memory-bound, event-driven, or hybrid.
"""

from typing import Dict


def classify_workload(flops_per_byte: float, event_ratio: float) -> Dict[str, str]:
    if event_ratio >= 0.7:
        category = "EVENT_DRIVEN_NEUROMORPHIC"
    elif flops_per_byte >= 20.0:
        category = "COMPUTE_BOUND_ACCELERATOR"
    else:
        category = "MEMORY_FABRIC_STREAMING"
    return {"category": category}
