from desi_resource_intelligence.registry import ResourceRegistry
from desi_resource_intelligence.audit import AuditLog
from desi_resource_intelligence.ingestion.pipeline import IngestionPipeline
from desi_resource_intelligence.models import ResourceCandidate, ResourceKind

def test_ingestion_registers_and_audits(tmp_path):
    registry = ResourceRegistry(tmp_path / "catalogue.json")
    audit = AuditLog(tmp_path / "audit.jsonl")
    pipeline = IngestionPipeline(registry, audit)
    result = pipeline.register_candidate(ResourceCandidate("Paper", "DOI", ResourceKind.PUBLICATION))
    assert result.created
    assert "candidate_registered" in (tmp_path / "audit.jsonl").read_text()
