"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Laboratory quality control trend analyzer (educational/research simulation).
"""

from dataclasses import dataclass
from typing import Iterable, List, Tuple


@dataclass(frozen=True)
class QCTrendReport:
    analyte: str
    mean: float
    std_dev: float
    latest_value: float
    z_score: float
    flags: Tuple[str, ...]
    governance_boundary: str = "ClinicalSafetyBoundary: research/educational simulation only"


def analyze_qc_trend(analyte: str, values: Iterable[float]) -> QCTrendReport:
    series: List[float] = [float(v) for v in values]
    if len(series) < 2:
        raise ValueError("At least two QC observations are required.")

    mean = sum(series) / len(series)
    variance = sum((x - mean) ** 2 for x in series) / (len(series) - 1)
    std_dev = variance ** 0.5
    latest = series[-1]
    z_score = 0.0 if std_dev == 0.0 else (latest - mean) / std_dev

    flags: List[str] = []
    if abs(z_score) >= 3.0:
        flags.append("WESTGARD_1_3S_ALERT")
    elif abs(z_score) >= 2.0:
        flags.append("WESTGARD_1_2S_WARNING")

    if len(series) >= 3:
        last_three = series[-3:]
        if all(x > mean + std_dev for x in last_three) or all(x < mean - std_dev for x in last_three):
            flags.append("SHIFT_TREND_3_POINTS")

    return QCTrendReport(
        analyte=analyte,
        mean=round(mean, 4),
        std_dev=round(std_dev, 4),
        latest_value=round(latest, 4),
        z_score=round(z_score, 4),
        flags=tuple(flags),
    )
