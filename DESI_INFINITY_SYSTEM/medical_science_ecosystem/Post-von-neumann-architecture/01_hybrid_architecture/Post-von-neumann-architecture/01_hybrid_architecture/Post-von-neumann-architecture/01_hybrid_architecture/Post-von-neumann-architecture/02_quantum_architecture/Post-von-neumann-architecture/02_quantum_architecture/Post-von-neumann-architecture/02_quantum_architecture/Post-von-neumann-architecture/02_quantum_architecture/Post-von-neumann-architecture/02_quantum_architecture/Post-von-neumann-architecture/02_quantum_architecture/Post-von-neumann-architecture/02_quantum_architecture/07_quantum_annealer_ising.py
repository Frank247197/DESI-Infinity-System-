"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Quantum annealer Ising energy evaluator for combinatorial search.
"""

from typing import Dict, Sequence


def evaluate_ising_energy(spins: Sequence[int], couplings: Sequence[float]) -> Dict[str, object]:
    energy = 0.0
    for i in range(min(len(spins) - 1, len(couplings))):
        energy -= couplings[i] * spins[i] * spins[i + 1]
    return {"spin_count": len(spins), "energy": round(energy, 4)}
