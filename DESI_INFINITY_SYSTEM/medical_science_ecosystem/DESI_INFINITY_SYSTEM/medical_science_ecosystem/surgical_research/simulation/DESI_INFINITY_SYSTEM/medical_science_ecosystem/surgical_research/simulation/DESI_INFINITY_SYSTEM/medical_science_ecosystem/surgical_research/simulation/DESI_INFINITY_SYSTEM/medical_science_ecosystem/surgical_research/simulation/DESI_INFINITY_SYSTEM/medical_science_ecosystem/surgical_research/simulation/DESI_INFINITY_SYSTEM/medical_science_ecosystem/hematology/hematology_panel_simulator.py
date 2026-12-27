"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Simulated CBC and hemorrhage-response generator for training runs.
"""

from typing import Dict


def simulate_cbc_under_blood_loss(blood_loss_ml: float) -> Dict[str, float]:
    loss_factor = max(0.0, blood_loss_ml) / 1000.0
    hemoglobin = max(3.0, round(14.5 - (loss_factor * 5.2), 2))
    hematocrit = max(9.0, round(43.0 - (loss_factor * 15.0), 2))
    platelets = max(35.0, round(260.0 - (loss_factor * 95.0), 1))
    return {
        "hemoglobin_g_dl": hemoglobin,
        "hematocrit_pct": hematocrit,
        "platelets_10e3_ul": platelets,
    }
