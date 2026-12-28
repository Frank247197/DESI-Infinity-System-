"""DESI∞ INFINITY SYSTEM V6.2.0 — Immunology and serology cutoff/titer evaluator."""

from typing import Dict


def interpret_assay_cutoff(
    assay_name: str,
    signal_to_cutoff: float,
    equivocal_low: float = 0.9,
    equivocal_high: float = 1.1,
) -> Dict[str, object]:
    if signal_to_cutoff < equivocal_low:
        status = "NON_REACTIVE"
    elif signal_to_cutoff <= equivocal_high:
        status = "EQUIVOCAL_REPEAT"
    else:
        status = "REACTIVE_CONFIRM"
    return {
        "assay": assay_name,
        "sco": signal_to_cutoff,
        "status": status,
        "requires_human_review": status != "NON_REACTIVE",
    }
