"""DESI∞ INFINITY SYSTEM V6.2.0 — Scores claim risk based on active engine weaknesses."""

from typing import Dict, Iterable, List

_RISK_WEIGHTS: Dict[str, float] = {
    "framing_polarization": 0.22,
    "noisy_social_sources": 0.20,
    "zombie_citation_mismatch": 0.30,
    "over_claimed_summaries": 0.22,
    "parametric_cutoff_drift": 0.25,
    "sycophancy_under_pushback": 0.20,
    "fluent_overconfidence": 0.24,
    "polish_masking_uncertainty": 0.18,
    "consensus_over_primary_source": 0.26,
    "over_synthesis_from_noisy_snippets": 0.22,
}


def calculate_weakness_risk(active_signals: Iterable[str]) -> Dict[str, object]:
    unique = sorted({s.strip().lower() for s in active_signals if s.strip()})
    total = sum(_RISK_WEIGHTS.get(sig, 0.10) for sig in unique)
    score = round(min(1.0, total), 4)
    level = "CRITICAL" if score >= 0.65 else ("HIGH" if score >= 0.40 else ("MODERATE" if score >= 0.20 else "LOW"))
    return {
        "risk_score": score,
        "risk_level": level,
        "active_weaknesses": unique,
        "block_auto_accept": score >= 0.40,
    }
