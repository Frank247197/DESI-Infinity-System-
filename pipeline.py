from dataclasses import dataclass
from ..models import ResourceCandidate, ResourceRecord
from ..registry import ResourceRegistry
from ..audit import AuditLog

@dataclass
class IngestionResult:
    record: ResourceRecord
    created: bool
    message: str

class IngestionPipeline:
    def __init__(self, registry: ResourceRegistry, audit: AuditLog):
        self.registry, self.audit = registry, audit
    def register_candidate(self, candidate: ResourceCandidate) -> IngestionResult:
        before = {r.resource_id for r in self.registry.list()}
        record = self.registry.register(candidate)
        created = record.resource_id not in before
        self.audit.record("candidate_registered" if created else "candidate_seen",
                          record.resource_id, details={"source": candidate.source})
        return IngestionResult(record, created, "Metadata registered; human review required.")
