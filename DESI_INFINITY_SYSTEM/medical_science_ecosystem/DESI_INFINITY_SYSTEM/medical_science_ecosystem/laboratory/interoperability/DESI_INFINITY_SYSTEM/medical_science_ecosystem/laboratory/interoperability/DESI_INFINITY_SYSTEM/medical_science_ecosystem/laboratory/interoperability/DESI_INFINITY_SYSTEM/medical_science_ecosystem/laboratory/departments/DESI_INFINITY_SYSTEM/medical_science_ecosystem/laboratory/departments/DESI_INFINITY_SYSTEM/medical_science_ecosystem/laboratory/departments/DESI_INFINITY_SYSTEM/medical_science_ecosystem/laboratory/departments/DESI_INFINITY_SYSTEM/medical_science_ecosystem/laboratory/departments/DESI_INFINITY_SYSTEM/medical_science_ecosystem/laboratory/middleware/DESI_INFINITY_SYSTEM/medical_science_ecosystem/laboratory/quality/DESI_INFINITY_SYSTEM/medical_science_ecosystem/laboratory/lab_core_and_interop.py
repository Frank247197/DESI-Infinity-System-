"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Consolidated lab contracts, HL7 v2, ASTM/LIS2-A2, FHIR, and terminology helpers.
Simulation/research modeling only — zero autonomous clinical authorization.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class ModeBoundary(str, Enum):
    SIMULATION_ONLY = "simulation_only"
    RESEARCH_SANDBOX = "research_sandbox"


@dataclass
class SafetyContext:
    system: str = "DESI∞ INFINITY SYSTEM"
    version: str = "V6.2.0"
    provider: str = "ATLAS Medical Intelligence"
    mode: ModeBoundary = ModeBoundary.SIMULATION_ONLY
    autonomous_clinical_authorization: bool = False
    citations: List[str] = field(default_factory=list)


@dataclass
class SpecimenContract:
    specimen_id: str
    container_type: str
    collected_at_iso: str
    cold_chain_temp_c: Optional[float] = None
    volume_ml: float = 3.0
    hemolyzed: bool = False
    clotted: bool = False
    chain_of_custody: List[str] = field(default_factory=list)


@dataclass
class OrderContract:
    order_id: str
    specimen_id: str
    panel_code: str
    priority: str = "ROUTINE"
    reflex_enabled: bool = True


@dataclass
class ResultContract:
    result_id: str
    order_id: str
    analyte: str
    value: float
    units: str
    loinc_code: str = ""
    ucum_units: str = ""
    flag: str = "UNKNOWN"
    requires_human_review: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)


_TERMINOLOGY: Dict[str, Dict[str, str]] = {
    "hemoglobin": {"loinc": "718-7", "ucum": "g/dL", "snomed": "38082009"},
    "glucose": {"loinc": "2345-7", "ucum": "mg/dL", "snomed": "365812005"},
    "lactate": {"loinc": "2524-7", "ucum": "mmol/L", "snomed": "365740002"},
    "fibrinogen": {"loinc": "3255-7", "ucum": "mg/dL", "snomed": "365756002"},
    "creatinine": {"loinc": "2160-0", "ucum": "mg/dL", "snomed": "365755003"},
}


def resolve_terminology(analyte: str) -> Optional[Dict[str, str]]:
    return _TERMINOLOGY.get(analyte.strip().lower())


def parse_hl7_message(raw_message: str) -> Dict[str, object]:
    segments: Dict[str, List[List[str]]] = {}
    for line in raw_message.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        fields = cleaned.split("|")
        segments.setdefault(fields[0], []).append(fields)
    observations = [
        {
            "set_id": obx[1] if len(obx) > 1 else "",
            "identifier": obx[3] if len(obx) > 3 else "",
            "value": obx[5] if len(obx) > 5 else "",
            "units": obx[6] if len(obx) > 6 else "",
            "flags": obx[8] if len(obx) > 8 else "",
        }
        for obx in segments.get("OBX", [])
    ]
    return {"segment_counts": {k: len(v) for k, v in segments.items()}, "observations": observations}


def parse_astm_frames(frames: List[str]) -> List[Dict[str, object]]:
    out: List[Dict[str, object]] = []
    for frame in frames:
        parts = frame.strip().lstrip("\x02").rstrip("\x03\r\n").split("|")
        out.append({"record_type": parts[0][1:] if len(parts[0]) > 1 else parts[0], "fields": parts[1:]})
    return out


def build_fhir_observation(obs_id: str, loinc_code: str, display: str, value: float, ucum_code: str) -> Dict[str, object]:
    return {
        "resourceType": "Observation",
        "id": obs_id,
        "status": "preliminary",
        "code": {"coding": [{"system": "http://loinc.org", "code": loinc_code, "display": display}]},
        "valueQuantity": {"value": value, "unit": ucum_code, "system": "http://unitsofmeasure.org", "code": ucum_code},
        "meta": {"tag": [{"system": "desi-infinity", "code": "SIMULATION_ONLY"}]},
    }
