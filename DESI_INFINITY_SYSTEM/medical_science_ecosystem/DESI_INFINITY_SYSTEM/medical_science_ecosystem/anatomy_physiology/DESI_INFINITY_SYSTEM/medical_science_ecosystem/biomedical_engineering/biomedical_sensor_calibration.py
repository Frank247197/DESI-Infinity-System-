"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Linear calibration and drift verification for simulated lab/OR telemetry sensors.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class CalibrationProfile:
    sensor_id: str
    slope: float
    offset: float
    max_drift_pct: float = 5.0


def apply_calibration(profile: CalibrationProfile, raw_value: float, reference_value: float) -> Dict[str, object]:
    calibrated = (raw_value * profile.slope) + profile.offset
    drift_pct = 0.0 if reference_value == 0.0 else abs(calibrated - reference_value) / abs(reference_value) * 100.0
    within_tolerance = drift_pct <= profile.max_drift_pct

    return {
        "sensor_id": profile.sensor_id,
        "calibrated_value": round(calibrated, 4),
        "drift_pct": round(drift_pct, 3),
        "within_tolerance": within_tolerance,
        "bridge_id": "ATLAS_MED_LAB_V6_2_0",
    }
