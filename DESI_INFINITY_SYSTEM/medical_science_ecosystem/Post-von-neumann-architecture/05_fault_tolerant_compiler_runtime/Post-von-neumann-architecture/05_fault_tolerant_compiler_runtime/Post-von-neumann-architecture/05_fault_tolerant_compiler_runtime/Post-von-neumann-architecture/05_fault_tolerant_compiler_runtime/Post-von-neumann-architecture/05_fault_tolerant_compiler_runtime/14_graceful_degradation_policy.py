"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Computes fallback compute tier when thermal or quota limits tighten.
"""

from typing import Dict


def compute_degradation_mode(thermal_pct: float, queue_depth: int) -> Dict[str, str]:
    if thermal_pct >= 95.0 or queue_depth > 1000:
        mode = "SHED_NON_CRITICAL_BATCH"
    elif thermal_pct >= 82.0:
        mode = "THROTTLE_CLOCK_DOMAINS"
    else:
        mode = "FULL_PERFORMANCE"
    return {"mode": mode}
