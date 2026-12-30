"""DESI∞ INFINITY SYSTEM V6.2.0 — Detects syndicated/reposted source clusters."""

from typing import Dict, Iterable, List


def audit_source_independence(domains: Iterable[str]) -> Dict[str, object]:
    normalized = [d.strip().lower() for d in domains if d.strip()]
    distinct = sorted(set(normalized))
    ratio = len(distinct) / max(1, len(normalized))
    return {
        "total_citations": len(normalized),
        "distinct_domains": len(distinct),
        "independence_ratio": round(ratio, 3),
        "echo_chamber_risk": ratio < 0.5 and len(normalized) >= 3,
    }
