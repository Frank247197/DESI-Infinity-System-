"""DESI∞ INFINITY SYSTEM V6.2.0 — Freshness decay for time-sensitive claims."""

from typing import Dict


def compute_freshness_weight(age_days: float, half_life_days: float = 30.0) -> Dict[str, object]:
    age = max(0.0, age_days)
    half_life = max(0.1, half_life_days)
    decay = 0.5 ** (age / half_life)
    return {
        "age_days": age,
        "half_life_days": half_life,
        "freshness_weight": round(decay, 4),
        "stale": decay < 0.25,
    }
