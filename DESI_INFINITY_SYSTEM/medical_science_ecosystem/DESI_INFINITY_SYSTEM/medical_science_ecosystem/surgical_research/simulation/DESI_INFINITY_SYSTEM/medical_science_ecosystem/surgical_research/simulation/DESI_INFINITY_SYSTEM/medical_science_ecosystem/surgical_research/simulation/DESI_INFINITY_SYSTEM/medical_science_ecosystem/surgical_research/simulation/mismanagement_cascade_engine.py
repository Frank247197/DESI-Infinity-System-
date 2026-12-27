"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Models how delayed lab counts or unaddressed mismanagement escalate a scenario.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class CascadeTracker:
    run_id: str
    delayed_count_cycles: int = 0
    escalation_risk: float = 0.1
    events: List[str] = field(default_factory=list)

    def record_delayed_lab_count(self, delay_sec: float) -> float:
        self.delayed_count_cycles += 1
        penalty = min(0.45, max(0.05, delay_sec / 120.0))
        self.escalation_risk = min(1.0, round(self.escalation_risk + penalty, 4))
        self.events.append(f"DELAYED_LAB_COUNT:{delay_sec}s")
        return self.escalation_risk

    def is_terminal_crisis(self) -> bool:
        return self.escalation_risk >= 0.9
