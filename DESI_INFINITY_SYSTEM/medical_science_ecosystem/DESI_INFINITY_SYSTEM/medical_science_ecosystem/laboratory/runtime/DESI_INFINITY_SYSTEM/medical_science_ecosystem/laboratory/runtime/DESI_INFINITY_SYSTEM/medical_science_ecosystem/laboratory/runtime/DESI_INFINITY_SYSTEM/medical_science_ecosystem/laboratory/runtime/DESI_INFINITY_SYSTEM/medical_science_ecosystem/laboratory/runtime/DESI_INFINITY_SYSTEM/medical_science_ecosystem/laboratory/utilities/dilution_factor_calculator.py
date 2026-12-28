"""DESI∞ INFINITY SYSTEM V6.2.0 — Serial and direct dilution helper."""

from typing import Dict


def compute_dilution(sample_vol_ul: float, diluent_vol_ul: float) -> Dict[str, float]:
    total = max(1e-9, sample_vol_ul + diluent_vol_ul)
    factor = total / max(1e-9, sample_vol_ul)
    return {"total_vol_ul": round(total, 3), "dilution_factor": round(factor, 4)}
