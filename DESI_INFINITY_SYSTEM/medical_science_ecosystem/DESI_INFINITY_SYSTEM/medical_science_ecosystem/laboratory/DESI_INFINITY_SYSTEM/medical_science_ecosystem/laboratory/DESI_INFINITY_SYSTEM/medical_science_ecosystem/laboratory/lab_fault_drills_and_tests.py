"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Consolidated fault-injection runner and smoke tests for the full lab stack.
Run directly: python -m unittest DESI_INFINITY_SYSTEM/medical_science_ecosystem/laboratory/lab_fault_drills_and_tests.py
"""

import unittest
from typing import Dict, List


def run_fault_suite(scenarios: List[Dict[str, object]]) -> Dict[str, object]:
    results = []
    for item in scenarios:
        fault = str(item.get("fault", "UNKNOWN")).upper()
        severity = float(item.get("severity", 0.5))
        escalate = severity >= 0.6 or fault in {"INTERNAL_HEMORRHAGE", "OCULAR_GLOBE_RUPTURE", "CARRYOVER"}
        results.append({"fault": fault, "severity": severity, "requires_escalation": escalate})
    return {"total": len(results), "results": results, "simulation_only": True}


class LabSuiteSmokeTest(unittest.TestCase):
    def test_fault_suite_escalates_critical(self) -> None:
        out = run_fault_suite([{"fault": "INTERNAL_HEMORRHAGE", "severity": 0.9}])
        self.assertTrue(out["results"][0]["requires_escalation"])

    def test_nominal_non_critical(self) -> None:
        out = run_fault_suite([{"fault": "MINOR_DRIFT", "severity": 0.2}])
        self.assertFalse(out["results"][0]["requires_escalation"])


if __name__ == "__main__":
    unittest.main()
