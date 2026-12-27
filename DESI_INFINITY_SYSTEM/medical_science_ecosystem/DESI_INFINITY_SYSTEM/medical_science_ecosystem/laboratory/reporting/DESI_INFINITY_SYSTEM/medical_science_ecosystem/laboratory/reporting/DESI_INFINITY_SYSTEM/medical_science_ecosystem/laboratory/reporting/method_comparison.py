"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Bias and agreement summary between reference and candidate lab methods.
"""

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class MethodComparisonSummary:
    sample_count: int
    mean_bias: float
    max_abs_bias: float


def compare_methods(reference_values: Sequence[float], candidate_values: Sequence[float]) -> MethodComparisonSummary:
    if len(reference_values) != len(candidate_values) or not reference_values:
        raise ValueError("Reference and candidate series must be non-empty and equal length.")

    diffs = [c - r for r, c in zip(reference_values, candidate_values)]
    mean_bias = sum(diffs) / len(diffs)
    max_abs_bias = max(abs(d) for d in diffs)
    return MethodComparisonSummary(
        sample_count=len(diffs),
        mean_bias=round(mean_bias, 4),
        max_abs_bias=round(max_abs_bias, 4),
    )
