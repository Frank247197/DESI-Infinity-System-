"""DESI∞ INFINITY SYSTEM V6.2.0 — FHIR Observation/DiagnosticReport bundle builder."""

from typing import Dict, List


def build_fhir_observation(
    obs_id: str,
    loinc_code: str,
    display: str,
    value: float,
    unit: str,
    ucum_code: str,
) -> Dict[str, object]:
    return {
        "resourceType": "Observation",
        "id": obs_id,
        "status": "preliminary",
        "code": {
            "coding": [{"system": "http://loinc.org", "code": loinc_code, "display": display}]
        },
        "valueQuantity": {
            "value": value,
            "unit": unit,
            "system": "http://unitsofmeasure.org",
            "code": ucum_code,
        },
        "meta": {"tag": [{"system": "desi-infinity", "code": "SIMULATION_ONLY"}]},
    }


def build_fhir_diagnostic_report(report_id: str, observation_ids: List[str]) -> Dict[str, object]:
    return {
        "resourceType": "DiagnosticReport",
        "id": report_id,
        "status": "partial",
        "result": [{"reference": f"Observation/{oid}"} for oid in observation_ids],
    }
