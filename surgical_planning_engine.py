"""DESI Infinity System - Surgical Planning Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass, field
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class SurgicalStep:
    step_number: int
    action: str
    expected_duration_min: int
    contingency_plan: str = ""

@dataclass
class SurgicalPlan:
    plan_id: str
    procedure_name: str
    steps: List[SurgicalStep] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.plan_id or not self.procedure_name:
            raise ValueError("plan_id and procedure_name required")
        if not self.steps:
            raise ValueError("A surgical plan must have at least one step")

class SurgicalPlanningEngine:
    def __init__(self) -> None:
        self._plans: Dict[str, SurgicalPlan] = {}

    def register_plan(self, plan: SurgicalPlan) -> None:
        if plan.plan_id in self._plans:
            raise ValueError(f"duplicate plan_id: {plan.plan_id}")
        self._plans[plan.plan_id] = plan

    def get_plan_timeline(self, plan_id: str) -> int:
        """Calculates the total expected minutes for the surgery."""
        if plan_id not in self._plans:
            raise ValueError("Plan not found")
        return sum(step.expected_duration_min for step in self._plans[plan_id].steps)

    def get_critical_contingencies(self, plan_id: str) -> List[str]:
        if plan_id not in self._plans:
            raise ValueError("Plan not found")
        return [s.contingency_plan for s in self._plans[plan_id].steps if s.contingency_plan]

def self_test() -> bool:
    engine = SurgicalPlanningEngine()
    plan = SurgicalPlan("P1", "Laparoscopic Cholecystectomy", [
        SurgicalStep(1, "Port placement", 15),
        SurgicalStep(2, "Dissection of Calot's triangle", 30, "Convert to open if anatomy unclear"),
        SurgicalStep(3, "Clipping and cutting cystic duct", 15)
    ])
    engine.register_plan(plan)
    
    assert engine.get_plan_timeline("P1") == 60
    assert len(engine.get_critical_contingencies("P1")) == 1
    print("surgical_planning_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
