"""DESI∞ INFINITY SYSTEM V6.2.0 — Estimates sample-to-sample carryover risk."""

from typing import Dict


def estimate_carryover(prior_conc: float, current_conc: float, ratio_threshold: float = 20.0) -> Dict[str, object]:
    ratio = prior_conc / max(1e-6, current_conc)
    return {
        "ratio": round(ratio, 3),
        "flagged": ratio >= ratio_threshold,
    }
