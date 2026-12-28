"""DESI∞ INFINITY SYSTEM V6.2.0 — Rule-based autoverification with mandatory human hold."""

from typing import Dict, List


def evaluate_autoverification(
    analyte: str,
    value: float,
    low_ref: float,
    high_ref: float,
    delta_exceeded: bool,
    specimen_rejected: bool,
    qc_ok: bool,
) -> Dict[str, object]:
    holds: List[str] = []
    if specimen_rejected:
        holds.append("SPECIMEN_REJECTED")
    if not qc_ok:
        holds.append("QC_FAILURE")
    if delta_exceeded:
        holds.append("DELTA_CHECK_HOLD")
    if value < low_ref or value > high_ref:
        holds.append("OUT_OF_RANGE_REVIEW")

    return {
        "analyte": analyte,
        "autoverified": len(holds) == 0,
        "holds": holds,
        "autonomous_clinical_authorization": False,
    }
