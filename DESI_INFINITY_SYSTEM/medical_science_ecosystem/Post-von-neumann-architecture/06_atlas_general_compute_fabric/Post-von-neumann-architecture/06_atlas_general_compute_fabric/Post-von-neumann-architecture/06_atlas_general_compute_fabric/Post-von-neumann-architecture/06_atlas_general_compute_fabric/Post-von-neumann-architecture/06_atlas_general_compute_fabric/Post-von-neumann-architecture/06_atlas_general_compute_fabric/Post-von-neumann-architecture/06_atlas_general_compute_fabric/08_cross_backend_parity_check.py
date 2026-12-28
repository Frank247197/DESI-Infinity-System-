"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Compares numerical outputs between reference and post-von-Neumann backends.
"""

from typing import Dict, Sequence


def compare_outputs(ref: Sequence[float], candidate: Sequence[float], abs_tol: float = 1e-2) -> Dict[str, object]:
    diffs = [abs(a - b) for a, b in zip(ref, candidate)]
    max_diff = max(diffs, default=0.0)
    return {"count": len(diffs), "max_diff": round(max_diff, 6), "within_tol": max_diff <= abs_tol}
