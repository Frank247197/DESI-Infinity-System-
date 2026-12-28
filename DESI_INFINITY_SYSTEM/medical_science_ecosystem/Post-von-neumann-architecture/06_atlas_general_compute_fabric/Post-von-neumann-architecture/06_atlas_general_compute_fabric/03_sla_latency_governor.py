"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Evaluates tail-latency budgets across multi-tier compute pipelines.
"""

from typing import Dict, Sequence


def check_p99_sla(latencies_ms: Sequence[float], target_ms: float) -> Dict[str, object]:
    if not latencies_ms:
        return {"p99_ms": 0.0, "target_ms": target_ms, "compliant": True}
    ordered = sorted(latencies_ms)
    idx = min(len(ordered) - 1, int(0.99 * (len(ordered) - 1)))
    p99 = ordered[idx]
    return {"p99_ms": round(p99, 3), "target_ms": target_ms, "compliant": p99 <= target_ms}
