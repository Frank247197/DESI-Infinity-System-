"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Simulated intraoperative complication and failure-to-rescue training engine.
Educational/research simulation only — no clinical authorization.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class ComplicationType(str, Enum):
    INTERNAL_HEMORRHAGE = "internal_hemorrhage"
    OCULAR_GLOBE_RUPTURE = "ocular_globe_rupture"
    UNCONTROLLED_BLEEDING = "uncontrolled_bleeding"


class SimulationOutcome(str, Enum):
    STABILIZED = "stabilized"
    ACTIVE_CRITICAL = "active_critical"
    SIMULATION_FAILURE = "simulation_failure"


@dataclass
class ComplicationState:
    scenario_id: str
    complication: ComplicationType
    elapsed_sec: float = 0.0
    time_limit_sec: float = 120.0
    blood_loss_ml: float = 0.0
    bleed_rate_ml_per_sec: float = 12.0
    hemoglobin_g_dl: float = 14.0
    interventions_applied: List[str] = field(default_factory=list)
    outcome: SimulationOutcome = SimulationOutcome.ACTIVE_CRITICAL
    governance_note: str = (
        "ClinicalSafetyBoundary: simulated surgical/lab training only"
    )

    def tick(self, dt_sec: float) -> SimulationOutcome:
        if self.outcome != SimulationOutcome.ACTIVE_CRITICAL:
            return self.outcome

        self.elapsed_sec += max(0.0, dt_sec)
        added_loss = self.bleed_rate_ml_per_sec * max(0.0, dt_sec)
        self.blood_loss_ml += added_loss
        # Simplified educational dilution/loss curve
        self.hemoglobin_g_dl = max(2.0, self.hemoglobin_g_dl - (added_loss * 0.015))

        if self.elapsed_sec >= self.time_limit_sec or self.hemoglobin_g_dl <= 4.5:
            self.outcome = SimulationOutcome.SIMULATION_FAILURE
        return self.outcome

    def apply_management(self, action: str, bleed_reduction_ratio: float = 0.85) -> Dict[str, object]:
        action_key = action.strip().upper()
        self.interventions_applied.append(action_key)

        if self.outcome == SimulationOutcome.SIMULATION_FAILURE:
            return {
                "scenario_id": self.scenario_id,
                "accepted": False,
                "reason": "WINDOW_EXPIRED_SIMULATION_FAILED",
                "outcome": self.outcome.value,
            }

        clamped = min(max(bleed_reduction_ratio, 0.0), 1.0)
        self.bleed_rate_ml_per_sec *= (1.0 - clamped)

        if self.bleed_rate_ml_per_sec <= 0.5:
            self.outcome = SimulationOutcome.STABILIZED

        return {
            "scenario_id": self.scenario_id,
            "accepted": True,
            "action": action_key,
            "remaining_bleed_rate": round(self.bleed_rate_ml_per_sec, 3),
            "outcome": self.outcome.value,
        }
