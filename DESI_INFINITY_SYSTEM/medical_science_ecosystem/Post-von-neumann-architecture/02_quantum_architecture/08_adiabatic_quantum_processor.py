"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Adiabatic evolution schedule helper checking Landau-Zener gap constraints.
"""

from typing import Dict


def adiabatic_schedule(total_time_us: float, min_spectral_gap: float) -> Dict[str, object]:
    safe_gap = max(1e-6, min_spectral_gap)
    recommended_us = round(10.0 / (safe_gap ** 2), 2)
    return {
        "total_time_us": total_time_us,
        "min_spectral_gap": min_spectral_gap,
        "recommended_min_us": recommended_us,
        "adiabatic_margin_ok": total_time_us >= recommended_us,
    }
