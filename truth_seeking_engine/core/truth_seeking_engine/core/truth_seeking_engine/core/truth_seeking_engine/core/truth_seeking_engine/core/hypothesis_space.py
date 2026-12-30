"""DESI∞ INFINITY SYSTEM V6.2.0 — Competing hypotheses and posterior weights."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Hypothesis:
    hyp_id: str
    summary: str
    prior: float
    likelihood: float = 1.0

    def posterior_score(self) -> float:
        return max(0.0, self.prior * self.likelihood)


def normalize_posteriors(hypotheses: List[Hypothesis]) -> Dict[str, float]:
    raw = {h.hyp_id: h.posterior_score() for h in hypotheses}
    total = sum(raw.values())
    if total <= 0.0:
        even = round(1.0 / max(1, len(raw)), 6)
        return {k: even for k in raw}
    return {k: round(v / total, 6) for k, v in raw.items()}
