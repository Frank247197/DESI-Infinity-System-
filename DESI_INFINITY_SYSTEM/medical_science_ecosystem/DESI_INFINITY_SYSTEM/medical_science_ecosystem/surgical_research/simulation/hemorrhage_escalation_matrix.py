"""DESI∞ INFINITY SYSTEM V6.2.0 — Severity tiers for simulated bleeding drills."""

from typing import Dict


def classify_hemorrhage_tier(estimated_loss_pct: float) -> Dict[str, object]:
    if estimated_loss_pct >= 40.0:
        tier = "CLASS_IV_CRITICAL"
    elif estimated_loss_pct >= 30.0:
        tier = "CLASS_III_SEVERE"
    elif estimated_loss_pct >= 15.0:
        tier = "CLASS_II_MODERATE"
    else:
        tier = "CLASS_I_EARLY"
    return {"estimated_loss_pct": estimated_loss_pct, "tier": tier, "simulation_only": True}
