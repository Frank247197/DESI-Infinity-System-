"""DESI∞ INFINITY SYSTEM V6.2.0 — Separates wording polish from epistemic confidence."""

from typing import Dict, List


def format_epistemic_envelope(
    verdict: str,
    confidence: float,
    missing_evidence: List[str],
    risk_level: str,
) -> Dict[str, object]:
    return {
        "verdict": verdict,
        "confidence": round(max(0.0, min(1.0, confidence)), 4),
        "risk_level": risk_level,
        "missing_evidence": missing_evidence,
        "polish_must_not_hide_uncertainty": True,
    }
