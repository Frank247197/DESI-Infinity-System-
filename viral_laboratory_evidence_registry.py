"""DESI Infinity System - Viral Laboratory Evidence Registry (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class LabFinding:
    finding_id: str
    virus_id: str
    parameter: str # e.g., Lymphocytes, LDH, CRP
    direction: str # "elevated", "decreased", "normal"
    severity_association: str # "mild", "severe", "none"

    def __post_init__(self) -> None:
        if not self.finding_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.direction not in ("elevated", "decreased", "normal"):
            raise ValueError("Invalid direction")
        if self.severity_association not in ("mild", "severe", "none"):
            raise ValueError("Invalid severity")

class LabEvidenceRegistry:
    def __init__(self) -> None:
        self._findings: Dict[str, LabFinding] = {}

    def add(self, finding: LabFinding) -> None:
        if finding.finding_id in self._findings:
            raise ValueError(f"duplicate finding_id: {finding.finding_id}")
        self._findings[finding.finding_id] = finding

    def by_virus(self, virus_id: str) -> List[LabFinding]:
        return [f for f in self._findings.values() if f.virus_id == virus_id]

    def severe_indicators(self, virus_id: str) -> List[LabFinding]:
        return [f for f in self.by_virus(virus_id) if f.severity_association == "severe"]

    def by_parameter(self, parameter: str) -> List[LabFinding]:
        return [f for f in self._findings.values() if f.parameter.lower() == parameter.lower()]

def self_test() -> bool:
    registry = LabEvidenceRegistry()
    registry.add(LabFinding("L1", "VS_sars2", "Lymphocytes", "decreased", "severe"))
    registry.add(LabFinding("L2", "VS_sars2", "CRP", "elevated", "severe"))
    registry.add(LabFinding("L3", "VS_sars2", "ALT", "elevated", "mild"))
    
    assert len(registry.by_virus("VS_sars2")) == 3
    assert len(registry.severe_indicators("VS_sars2")) == 2
    assert len(registry.by_parameter("crp")) == 1
    print("viral_laboratory_evidence_registry: OK")
    return True

if __name__ == "__main__":
    self_test()
