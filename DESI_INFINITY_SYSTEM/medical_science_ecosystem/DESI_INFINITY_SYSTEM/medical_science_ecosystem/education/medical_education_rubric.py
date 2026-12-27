"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Scoring rubric for laboratory and surgical simulation trainees.
"""

from typing import Dict


def score_drill(
    time_to_detect_sec: float,
    interventions_correct: int,
    escalated_in_time: bool,
) -> Dict[str, object]:
    score = 0
    if time_to_detect_sec <= 30.0:
        score += 40
    elif time_to_detect_sec <= 60.0:
        score += 20
    score += min(40, max(0, interventions_correct) * 20)
    if escalated_in_time:
        score += 20
    return {
        "system": "DESI∞ INFINITY SYSTEM V6.2.0",
        "score_pct": score,
        "passed": score >= 70,
        "simulation_only": True,
    }
