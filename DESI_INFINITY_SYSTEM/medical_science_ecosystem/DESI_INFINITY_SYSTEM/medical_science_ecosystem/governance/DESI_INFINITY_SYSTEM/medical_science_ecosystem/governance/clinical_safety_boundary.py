"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Enforces zero autonomous clinical authorization and simulation-vs-clinical separation.
"""

from typing import Dict


class ClinicalSafetyBoundary:
    SYSTEM_NAME = "DESI∞ INFINITY SYSTEM"
    VERSION = "V6.2.0"
    INTELLIGENCE = "ATLAS Medical Intelligence"

    @classmethod
    def check_action(cls, action_name: str, is_autonomous_clinical: bool) -> Dict[str, object]:
        if is_autonomous_clinical:
            return {
                "allowed": False,
                "action": action_name,
                "reason": "AUTONOMOUS_CLINICAL_AUTHORIZATION_PROHIBITED",
                "system": f"{cls.SYSTEM_NAME} {cls.VERSION}",
            }
        return {
            "allowed": True,
            "action": action_name,
            "mode": "EDUCATIONAL_OR_RESEARCH_SIMULATION",
            "system": f"{cls.SYSTEM_NAME} {cls.VERSION}",
        }
