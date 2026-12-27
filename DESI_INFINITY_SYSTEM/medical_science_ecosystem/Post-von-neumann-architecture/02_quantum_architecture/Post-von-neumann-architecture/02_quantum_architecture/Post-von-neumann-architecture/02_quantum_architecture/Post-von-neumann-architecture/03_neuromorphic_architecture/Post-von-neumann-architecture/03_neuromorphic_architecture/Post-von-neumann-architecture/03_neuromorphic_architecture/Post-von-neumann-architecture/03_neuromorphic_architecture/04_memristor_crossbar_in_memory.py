"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Analog compute-in-memory memristor crossbar matrix-vector evaluation.
"""

from typing import List


def crossbar_matvec(conductance_matrix: List[List[float]], voltages: List[float]) -> List[float]:
    outputs: List[float] = []
    for row in conductance_matrix:
        current = sum(g * v for g, v in zip(row, voltages))
        outputs.append(round(current, 4))
    return outputs
