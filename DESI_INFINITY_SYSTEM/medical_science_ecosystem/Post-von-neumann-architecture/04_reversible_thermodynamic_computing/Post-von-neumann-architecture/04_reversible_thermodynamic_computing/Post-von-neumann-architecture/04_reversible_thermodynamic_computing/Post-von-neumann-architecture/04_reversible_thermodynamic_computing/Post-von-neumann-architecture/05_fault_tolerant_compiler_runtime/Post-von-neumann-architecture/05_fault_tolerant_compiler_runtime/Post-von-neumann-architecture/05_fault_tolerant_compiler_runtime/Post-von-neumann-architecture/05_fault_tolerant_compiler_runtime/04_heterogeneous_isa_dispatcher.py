"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Selects target ISA backend based on workload sparsity and arithmetic intensity.
"""

from typing import Dict


def select_isa_backend(sparsity: float, arithmetic_intensity: float) -> Dict[str, str]:
    if sparsity >= 0.85:
        backend = "EVENT_DRIVEN_NEUROMORPHIC_ISA"
    elif arithmetic_intensity >= 64.0:
        backend = "TENSOR_SYSTOLIC_HYBRID_ISA"
    else:
        backend = "VECTOR_REVERSIBLE_ISA"
    return {"backend": backend, "engine": "ATLAS Medical Intelligence"}
