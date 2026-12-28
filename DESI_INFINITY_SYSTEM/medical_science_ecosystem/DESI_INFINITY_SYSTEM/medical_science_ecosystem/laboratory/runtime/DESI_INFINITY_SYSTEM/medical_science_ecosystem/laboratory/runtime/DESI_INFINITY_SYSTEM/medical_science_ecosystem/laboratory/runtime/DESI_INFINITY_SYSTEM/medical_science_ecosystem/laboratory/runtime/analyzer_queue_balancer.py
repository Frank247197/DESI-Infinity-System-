"""DESI∞ INFINITY SYSTEM V6.2.0 — Balances simulated lab samples across analyzers."""

from typing import Dict, List


def balance_samples(sample_ids: List[str], analyzer_count: int) -> Dict[str, List[str]]:
    buckets: Dict[str, List[str]] = {f"analyzer_{i + 1}": [] for i in range(max(1, analyzer_count))}
    keys = list(buckets.keys())
    for idx, sid in enumerate(sample_ids):
        buckets[keys[idx % len(keys)]].append(sid)
    return buckets
