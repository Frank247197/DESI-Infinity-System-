"""DESI∞ INFINITY SYSTEM V6.2.0 — Generates structured falsification challenges."""

from typing import Dict, List


def build_falsification_checklist(claim: str, domain: str = "general") -> Dict[str, object]:
    challenges: List[str] = [
        f"What primary source directly contradicts: '{claim}'?",
        "Does the claim rely on syndicated copies of a single press release?",
        "Would the verdict flip if emotional or partisan framing were reversed?",
        "Is this claim time-sensitive and potentially outdated right now?",
    ]
    if domain.lower() in {"medical", "laboratory", "clinical"}:
        challenges.append("Does this cross the simulation-only safety boundary or imply autonomous clinical use?")
    return {"domain": domain, "challenges": challenges, "challenge_count": len(challenges)}
