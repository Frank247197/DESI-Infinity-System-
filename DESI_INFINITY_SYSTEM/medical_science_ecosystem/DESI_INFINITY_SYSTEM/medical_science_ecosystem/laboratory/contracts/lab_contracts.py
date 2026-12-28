"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Canonical data contracts for specimens, orders, results, QC series, and audit events.
Simulation/research modeling only — zero autonomous clinical authorization.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class ModeBoundary(str, Enum):
    SIMULATION_ONLY = "simulation_only"
    RESEARCH_SANDBOX = "research_sandbox"
    VALIDATED_SHADOW = "validated_shadow"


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
