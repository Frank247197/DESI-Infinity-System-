"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Compresses adjacent compatible compute nodes in an ATLAS intermediate representation.
"""

from typing import Dict, List


def fuse_linear_ops(ops: List[str]) -> Dict[str, object]:
    fused: List[str] = []
    for op in ops:
        if fused and fused[-1].startswith("FUSED_") and op in ("MATMUL", "BIAS", "ACT"):
            fused[-1] = f"{fused[-1]}+{op}"
        elif op in ("MATMUL", "BIAS", "ACT"):
            fused.append(f"FUSED_{op}")
        else:
            fused.append(op)
    return {"original_ops": len(ops), "fused_ops": len(fused), "ir": fused}
