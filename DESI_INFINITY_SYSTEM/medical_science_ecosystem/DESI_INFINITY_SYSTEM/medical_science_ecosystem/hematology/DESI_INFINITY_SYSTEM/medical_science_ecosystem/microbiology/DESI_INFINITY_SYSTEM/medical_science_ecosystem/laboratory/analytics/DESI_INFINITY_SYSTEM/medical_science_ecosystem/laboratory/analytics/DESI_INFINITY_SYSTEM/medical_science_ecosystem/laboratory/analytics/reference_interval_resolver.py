"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Reference interval lookup for research and educational laboratory modeling.
"""

from dataclasses import dataclass
from typing import Dict, Tuple


@dataclass(frozen=True)
class ReferenceInterval:
    analyte: str
    low: float
    high: float
    units: str
    source_note: str


_DEFAULT_INTERVALS: Dict[str, ReferenceInterval] = {
    "hemoglobin": ReferenceInterval("hemoglobin", 12.0, 17.5, "g/dL", "ATLAS_MED_LAB_V6_2_0_REF"),
    "glucose_fasting": ReferenceInterval("glucose_fasting", 70.0, 99.0, "mg/dL", "ATLAS_MED_LAB_V6_2_0_REF"),
    "creatinine": ReferenceInterval("creatinine", 0.6, 1.3, "mg/dL", "ATLAS_MED_LAB_V6_2_0_REF"),
}


def resolve_reference_interval(analyte: str) -> ReferenceInterval:
    key = analyte.strip().lower()
    if key not in _DEFAULT_INTERVALS:
        raise KeyError(f"Unknown reference interval for analyte: {analyte}")
    return _DEFAULT_INTERVALS[key]


def classify_value(analyte: str, value: float) -> Tuple[str, ReferenceInterval]:
    interval = resolve_reference_interval(analyte)
    if value < interval.low:
        status = "LOW"
    elif value > interval.high:
        status = "HIGH"
    else:
        status = "IN_RANGE"
    return status, interval
