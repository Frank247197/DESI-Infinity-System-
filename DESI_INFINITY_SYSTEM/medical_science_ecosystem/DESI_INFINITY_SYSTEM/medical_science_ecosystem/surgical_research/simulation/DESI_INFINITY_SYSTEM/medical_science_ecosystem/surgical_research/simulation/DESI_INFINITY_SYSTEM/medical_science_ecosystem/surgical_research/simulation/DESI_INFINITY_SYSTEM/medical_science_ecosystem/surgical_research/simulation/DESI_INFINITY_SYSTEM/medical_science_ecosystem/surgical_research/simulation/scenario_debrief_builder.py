"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Builds structured after-action debriefs for critical lab and surgical drills.
"""

from typing import Dict, List


def build_debrief(
    scenario_id: str,
    outcome: str,
    actions_taken: List[str],
    citations: List[str],
) -> Dict[str, object]:
    return {
        "system": "DESI∞ INFINITY SYSTEM V6.2.0",
        "provider": "ATLAS Medical Intelligence",
        "scenario_id": scenario_id,
        "outcome": outcome,
        "actions_count": len(actions_taken),
        "actions_taken": list(actions_taken),
        "citations": list(citations),
        "safety_boundary": "ClinicalSafetyBoundary: training debrief only",
    }
