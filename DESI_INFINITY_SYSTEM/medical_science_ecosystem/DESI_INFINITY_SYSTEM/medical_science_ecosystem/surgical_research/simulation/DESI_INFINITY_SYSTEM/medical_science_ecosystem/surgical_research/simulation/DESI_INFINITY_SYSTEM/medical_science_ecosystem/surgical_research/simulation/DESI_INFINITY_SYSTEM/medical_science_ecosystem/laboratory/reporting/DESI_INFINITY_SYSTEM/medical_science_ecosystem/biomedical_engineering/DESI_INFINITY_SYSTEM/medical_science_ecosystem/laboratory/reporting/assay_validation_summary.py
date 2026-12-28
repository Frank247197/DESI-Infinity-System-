"""DESI∞ INFINITY SYSTEM V6.2.0 — Summarizes simulated assay verification checks."""

from typing import Dict


def build_validation_summary(assay_name: str, precision_cv_pct: float, recovery_pct: float) -> Dict[str, object]:
    passed = precision_cv_pct <= 5.0 and 90.0 <= recovery_pct <= 110.0
    return {
        "assay_name": assay_name,
        "precision_cv_pct": precision_cv_pct,
        "recovery_pct": recovery_pct,
        "passed": passed,
    }
