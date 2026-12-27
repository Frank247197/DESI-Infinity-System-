"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Delta-check evaluator comparing current and prior simulated lab values.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class DeltaCheckResult:
    analyte: str
    previous_value: float
    current_value: float
    absolute_delta: float
    percent_delta: Optional[float]
    exceeded_threshold: bool
    citation_required: bool = True


def evaluate_delta_check(
    analyte: str,
    previous_value: float,
    current_value: float,
    max_percent_delta: float = 25.0,
) -> DeltaCheckResult:
    abs_delta = current_value - previous_value
    if previous_value == 0.0:
        pct_delta: Optional[float] = None
        exceeded = current_value != 0.0
    else:
        pct_delta = (abs_delta / abs(previous_value)) * 100.0
        exceeded = abs(pct_delta) > max_percent_delta

    return DeltaCheckResult(
        analyte=analyte,
        previous_value=previous_value,
        current_value=current_value,
        absolute_delta=round(abs_delta, 4),
        percent_delta=None if pct_delta is None else round(pct_delta, 2),
        exceeded_threshold=exceeded,
    )
