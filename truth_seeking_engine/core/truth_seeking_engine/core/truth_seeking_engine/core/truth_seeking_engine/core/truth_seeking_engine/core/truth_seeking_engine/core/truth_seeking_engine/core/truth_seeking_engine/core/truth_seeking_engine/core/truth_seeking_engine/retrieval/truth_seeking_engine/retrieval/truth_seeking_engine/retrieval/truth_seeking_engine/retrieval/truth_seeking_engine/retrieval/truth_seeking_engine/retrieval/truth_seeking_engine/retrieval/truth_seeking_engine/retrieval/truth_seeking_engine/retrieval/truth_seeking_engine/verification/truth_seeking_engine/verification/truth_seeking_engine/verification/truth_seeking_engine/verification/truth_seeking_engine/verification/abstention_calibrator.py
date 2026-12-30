"""DESI∞ INFINITY SYSTEM V6.2.0 — Enforces calibrated refusal/abstention thresholds."""

from typing import Dict


def calibrate_verdict(
    support_score: float,
    contradiction_score: float,
    source_independence: float,
    entailed: bool,
) -> Dict[str, object]:
    if not entailed or source_independence < 0.4:
        decision = "ABSTAIN_INSUFFICIENT_GROUNDING"
    elif contradiction_score >= 0.45:
        decision = "CONTESTED_DIVERGENCE"
    elif support_score >= 0.75:
        decision = "VERIFIED_WITH_PROVENANCE"
    else:
        decision = "PROVISIONAL_LOW_CONFIDENCE"

    return {
        "decision": decision,
        "support_score": round(support_score, 4),
        "contradiction_score": round(contradiction_score, 4),
        "source_independence": round(source_independence, 4),
    }
