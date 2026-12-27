"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Iterative relaxation estimator for thermodynamic matrix inversion workloads.
"""

from typing import List


def relax_diagonal_system(diag: List[float], rhs: List[float], steps: int = 8) -> List[float]:
    n = min(len(diag), len(rhs))
    x = [0.0] * n
    for _ in range(max(1, steps)):
        for i in range(n):
            denom = diag[i] if abs(diag[i]) > 1e-9 else 1.0
            x[i] = round(0.5 * x[i] + 0.5 * (rhs[i] / denom), 5)
    return x
