"""DESI∞ INFINITY SYSTEM V6.2.0 — Detects real URLs paired with unsupported claims."""

from typing import Dict, Iterable, Set


def _tokens(text: str) -> Set[str]:
    return {t.strip(".,!?:;\"'()[]{}").lower() for t in text.split() if len(t) > 3}


def verify_claim_against_spans(claim: str, spans: Iterable[str], min_coverage: float = 0.45) -> Dict[str, object]:
    claim_terms = _tokens(claim)
    if not claim_terms:
        return {"entailed": False, "best_coverage": 0.0, "reason": "EMPTY_CLAIM"}

    best = 0.0
    for span in spans:
        span_terms = _tokens(span)
        if not span_terms:
            continue
        coverage = len(claim_terms & span_terms) / len(claim_terms)
        if coverage > best:
            best = coverage

    return {
        "entailed": best >= min_coverage,
        "best_coverage": round(best, 4),
        "zombie_citation_risk": best < min_coverage,
    }
