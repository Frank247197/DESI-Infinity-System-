"""DESI∞ INFINITY SYSTEM V6.2.0 — Flags user-flattery and leading-premise bias."""

from typing import Dict

_LEADING_PHRASES = ("you're right that", "obviously", "as everyone knows", "clearly proves")


def detect_leading_bias(prompt: str) -> Dict[str, object]:
    lowered = prompt.lower()
    matched = [p for p in _LEADING_PHRASES if p in lowered]
    return {"leading_bias_detected": bool(matched), "matched_phrases": matched}
