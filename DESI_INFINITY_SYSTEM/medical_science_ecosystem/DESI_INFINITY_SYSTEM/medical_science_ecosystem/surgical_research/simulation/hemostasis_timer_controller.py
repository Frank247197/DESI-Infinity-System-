"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Tracks bleeding windows, suture/packing attempts, and failure-to-rescue thresholds
for simulated surgical and laboratory training scenarios.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class HemostasisTimer:
    scenario_id: str
    remaining_sec: float
    critical_threshold_ml_min: float
    current_rate_ml_min: float
    attempts: int = 0
    max_attempts: int = 4
    status: str = "ACTIVE_CRITICAL"
    governance_boundary: str = "ClinicalSafetyBoundary: research/educational simulation only"

    def step(self, dt_sec: float, rate_delta_ml_min: float = 0.0) -> Dict[str, object]:
        if self.status != "ACTIVE_CRITICAL":
            return self.snapshot()

        self.remaining_sec = max(0.0, self.remaining_sec - max(0.0, dt_sec))
        self.current_rate_ml_min = max(0.0, self.current_rate_ml_min + rate_delta_ml_min)

        if self.current_rate_ml_min <= 5.0:
            self.status = "CONTROLLED"
        elif self.remaining_sec <= 0.0:
            self.status = "FAILURE_TO_RESCUE"

        return self.snapshot()

    def apply_intervention(self, reduction_ml_min: float) -> Dict[str, object]:
        self.attempts += 1
        if self.status != "ACTIVE_CRITICAL":
            return self.snapshot()

        self.current_rate_ml_min = max(0.0, self.current_rate_ml_min - max(0.0, reduction_ml_min))
        if self.current_rate_ml_min <= 5.0:
            self.status = "CONTROLLED"
        elif self.attempts >= self.max_attempts:
            self.status = "FAILURE_TO_RESCUE"

        return self.snapshot()

    def snapshot(self) -> Dict[str, object]:
        return {
            "scenario_id": self.scenario_id,
            "remaining_sec": round(self.remaining_sec, 2),
            "current_rate_ml_min": round(self.current_rate_ml_min, 2),
            "critical_threshold_ml_min": self.critical_threshold_ml_min,
            "attempts": self.attempts,
            "status": self.status,
            "autonomous_clinical_authorization": False,
        }
