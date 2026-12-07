"""DESI Infinity System - Viral Host Genomics Integrator (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

IMPACTS = ("protective", "risk", "neutral", "unknown")

@dataclass
class HostGenomicVariant:
    record_id: str
    virus_id: str
    host_gene: str
    host_variant: str # e.g., rsID or mutation
    impact_on_infection: str
    evidence_level: str

    def __post_init__(self) -> None:
        if not self.record_id or not self.virus_id:
            raise ValueError("IDs required")
        if self.impact_on_infection not in IMPACTS:
            raise ValueError(f"Invalid impact: {self.impact_on_infection}")

class HostGenomicsIntegrator:
    def __init__(self) -> None:
        self._records: Dict[str, HostGenomicVariant] = {}

    def add(self, record: HostGenomicVariant) -> None:
        if record.record_id in self._records:
            raise ValueError(f"duplicate record_id: {record.record_id}")
        self._records[record.record_id] = record

    def by_virus(self, virus_id: str) -> List[HostGenomicVariant]:
        return [r for r in self._records.values() if r.virus_id == virus_id]

    def by_gene(self, gene: str) -> List[HostGenomicVariant]:
        return [r for r in self._records.values() if r.host_gene == gene]

    def protective_variants(self, virus_id: str) -> List[HostGenomicVariant]:
        return [r for r in self.by_virus(virus_id) if r.impact_on_infection == "protective"]

    def risk_variants(self, virus_id: str) -> List[HostGenomicVariant]:
        return [r for r in self.by_virus(virus_id) if r.impact_on_infection == "risk"]

def self_test() -> bool:
    integrator = HostGenomicsIntegrator()
    integrator.add(HostGenomicVariant("H1", "VS_hiv1", "CCR5", "delta32", "protective", "strong"))
    integrator.add(HostGenomicVariant("H2", "VS_sars2", "TMPRSS2", "rs123456", "risk", "moderate"))
    integrator.add(HostGenomicVariant("H3", "VS_sars2", "ACE2", "rs789012", "neutral", "weak"))
    
    assert len(integrator.by_virus("VS_sars2")) == 2
    assert len(integrator.by_gene("CCR5")) == 1
    assert len(integrator.protective_variants("VS_hiv1")) == 1
    assert len(integrator.risk_variants("VS_sars2")) == 1
    print("viral_host_genomics_integrator: OK")
    return True

if __name__ == "__main__":
    self_test()
