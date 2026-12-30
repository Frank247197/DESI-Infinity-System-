"""DESI∞ INFINITY SYSTEM V6.2.0 — Weights sources by provenance tier."""

from typing import Dict

_TIER_WEIGHTS: Dict[str, float] = {
    "primary_peer_reviewed": 0.95,
    "official_standard": 0.92,
    "reputable_wire": 0.80,
    "technical_docs": 0.82,
    "social_stream": 0.35,
    "anonymous_blog": 0.20,
}


def score_source_tier(tier: str) -> Dict[str, object]:
    key = tier.strip().lower()
    weight = _TIER_WEIGHTS.get(key, 0.45)
    return {"tier": key, "weight": weight, "corroboration_required": weight < 0.85}
