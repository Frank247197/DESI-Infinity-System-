"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Computes operations-per-joule efficiency metrics for architecture comparisons.
"""

from typing import Dict


def ops_per_joule(total_ops: float, energy_joules: float) -> Dict[str, float]:
    eff = total_ops / max(1e-9, energy_joules)
    return {"ops_per_joule": round(eff, 3)}
