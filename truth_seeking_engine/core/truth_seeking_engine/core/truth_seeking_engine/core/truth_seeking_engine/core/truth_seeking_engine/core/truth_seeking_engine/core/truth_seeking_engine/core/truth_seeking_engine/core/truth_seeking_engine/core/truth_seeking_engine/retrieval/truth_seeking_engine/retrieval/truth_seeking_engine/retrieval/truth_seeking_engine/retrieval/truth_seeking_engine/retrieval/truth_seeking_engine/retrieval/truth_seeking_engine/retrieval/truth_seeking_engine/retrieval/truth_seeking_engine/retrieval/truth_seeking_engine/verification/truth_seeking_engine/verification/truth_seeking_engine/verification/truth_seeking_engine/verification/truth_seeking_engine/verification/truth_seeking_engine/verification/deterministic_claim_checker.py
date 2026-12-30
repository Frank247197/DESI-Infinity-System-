"""DESI∞ INFINITY SYSTEM V6.2.0 — Checks numeric bounds and date ordering deterministically."""

from typing import Dict


def check_numeric_claim(claimed: float, observed: float, rel_tol: float = 0.05) -> Dict[str, object]:
    denom = max(abs(observed), 1e-9)
    rel_error = abs(claimed - observed) / denom
    return {
        "claimed": claimed,
        "observed": observed,
        "relative_error": round(rel_error, 5),
        "matches_tolerance": rel_error <= rel_tol,
    }


def check_chronology(event_year: int, reference_year: int) -> Dict[str, object]:
    return {
        "event_year": event_year,
        "reference_year": reference_year,
        "chronologically_consistent": event_year <= reference_year,
    }
