"""DESI∞ INFINITY SYSTEM V6.2.0 — CAPA ticket registry and fault-injection runner."""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class CapaTicket:
    ticket_id: str
    root_cause_category: str
    description: str
    status: str = "OPEN"
    corrective_actions: List[str] = field(default_factory=list)

    def add_action(self, action: str) -> None:
        self.corrective_actions.append(action)

    def close(self) -> bool:
        if not self.corrective_actions:
            return False
        self.status = "CLOSED"
        return True


def run_fault_suite(scenarios: List[Dict[str, object]]) -> Dict[str, object]:
    results = []
    for item in scenarios:
        fault = str(item.get("fault", "UNKNOWN"))
        severity = float(item.get("severity", 0.5))
        results.append(
            {
                "fault": fault,
                "severity": severity,
                "requires_escalation": severity >= 0.6 or fault in {"HEMORRHAGE", "GLOBE_RUPTURE", "CARRYOVER"},
            }
        )
    return {"total": len(results), "results": results, "simulation_only": True}
