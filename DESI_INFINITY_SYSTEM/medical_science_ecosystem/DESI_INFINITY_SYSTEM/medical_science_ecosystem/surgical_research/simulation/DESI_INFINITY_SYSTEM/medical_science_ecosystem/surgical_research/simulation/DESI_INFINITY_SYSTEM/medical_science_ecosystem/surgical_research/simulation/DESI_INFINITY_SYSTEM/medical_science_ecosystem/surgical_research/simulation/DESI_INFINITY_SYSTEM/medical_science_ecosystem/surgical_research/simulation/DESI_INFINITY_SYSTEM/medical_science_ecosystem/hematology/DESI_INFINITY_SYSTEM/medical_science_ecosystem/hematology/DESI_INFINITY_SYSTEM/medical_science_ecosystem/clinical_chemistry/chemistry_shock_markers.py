"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Clinical chemistry perfusion/shock marker evaluator for research simulations.
"""

from typing import Dict


def evaluate_perfusion_panel(lactate_mmol_l: float, base_deficit_meq_l: float) -> Dict[str, object]:
    tier = "NORMAL"
    if lactate_mmol_l >= 6.0 or base_deficit_meq_l >= 10.0:
        tier = "CRITICAL_HYPOPERFUSION"
    elif lactate_mmol_l >= 2.5 or base_deficit_meq_l >= 5.0:
        tier = "ELEVATED_STRESS"
    return {
        "lactate_mmol_l": lactate_mmol_l,
        "base_deficit_meq_l": base_deficit_meq_l,
        "tier": tier,
    }
