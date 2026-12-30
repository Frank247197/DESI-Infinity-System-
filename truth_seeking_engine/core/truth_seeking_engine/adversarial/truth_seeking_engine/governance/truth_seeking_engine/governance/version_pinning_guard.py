"""DESI∞ INFINITY SYSTEM V6.2.0 — Prevents silent model/benchmark version drift."""

from typing import Dict


def check_version_pin(expected_version: str, observed_version: str) -> Dict[str, object]:
    match = expected_version.strip() == observed_version.strip()
    return {
        "expected": expected_version,
        "observed": observed_version,
        "pinned": match,
        "action": "PROCEED" if match else "INVALIDATE_CACHED_BENCHMARK",
    }
