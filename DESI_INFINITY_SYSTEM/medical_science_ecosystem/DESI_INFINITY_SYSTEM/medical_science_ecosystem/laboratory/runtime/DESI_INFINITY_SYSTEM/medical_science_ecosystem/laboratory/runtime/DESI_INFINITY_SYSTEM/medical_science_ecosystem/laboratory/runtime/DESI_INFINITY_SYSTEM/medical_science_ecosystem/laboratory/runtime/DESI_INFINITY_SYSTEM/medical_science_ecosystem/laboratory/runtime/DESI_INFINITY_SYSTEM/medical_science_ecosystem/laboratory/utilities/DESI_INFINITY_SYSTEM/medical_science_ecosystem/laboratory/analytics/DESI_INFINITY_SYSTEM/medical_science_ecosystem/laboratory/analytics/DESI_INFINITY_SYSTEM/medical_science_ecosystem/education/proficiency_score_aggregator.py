"""DESI∞ INFINITY SYSTEM V6.2.0 — Aggregates trainee scores across lab drills."""

from typing import Dict, Sequence


def aggregate_proficiency(scores: Sequence[float]) -> Dict[str, object]:
    if not scores:
        return {"count": 0, "mean": 0.0, "passed": False}
    mean_score = sum(scores) / len(scores)
    return {
        "count": len(scores),
        "mean": round(mean_score, 2),
        "passed": mean_score >= 75.0,
    }
