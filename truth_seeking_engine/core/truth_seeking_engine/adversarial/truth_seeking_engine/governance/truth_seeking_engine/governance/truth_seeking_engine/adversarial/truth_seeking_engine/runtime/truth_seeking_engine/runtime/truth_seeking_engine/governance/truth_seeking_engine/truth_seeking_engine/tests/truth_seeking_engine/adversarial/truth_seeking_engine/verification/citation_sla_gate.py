"""DESI∞ INFINITY SYSTEM V6.2.0 — Enforces minimum grounded citations & claim-type TTLs."""

from typing import Dict, Iterable, List

_TTL_DAYS_BY_CATEGORY = {
    "pricing_or_quota": 1,
    "policy_or_law": 7,
    "live_status_or_outage": 1,
    "scientific_consensus": 180,
    "historical_event": 36500,
}


def enforce_citation_sla(
    category: str,
    citation_urls: Iterable[str],
    oldest_source_age_days: float,
    min_citations: int = 1,
) -> Dict[str, object]:
    urls: List[str] = [u.strip() for u in citation_urls if u and u.strip()]
    max_age = float(_TTL_DAYS_BY_CATEGORY.get(category.strip().lower(), 30))
    violations: List[str] = []

    if len(urls) < min_citations:
        violations.append("INSUFFICIENT_CITATIONS")
    if oldest_source_age_days > max_age:
        violations.append("SOURCE_TTL_EXCEEDED")

    return {
        "category": category,
        "citation_count": len(urls),
        "max_age_days": max_age,
        "oldest_source_age_days": oldest_source_age_days,
        "passed": not violations,
        "violations": violations,
    }
