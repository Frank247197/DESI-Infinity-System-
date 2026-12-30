"""DESI∞ INFINITY SYSTEM V6.2.0 — Multi-hop & counter-evidence query generator."""

from typing import Dict, List


def plan_verification_queries(claim: str, hops: int = 3) -> Dict[str, object]:
    base = claim.strip()
    queries = [
        f"primary source evidence {base}",
        f"critique counterargument {base}",
        f"official documentation verification {base}",
    ]
    return {"claim": base, "hops": max(1, hops), "queries": queries[: max(1, hops)]}
