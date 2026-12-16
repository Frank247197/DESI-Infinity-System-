from ..models import ResourceRecord
from ..policy import GovernancePolicy

class AtlasResourceBridge:
    """Returns approved metadata for ATLAS retrieval; not raw clinical advice."""
    def __init__(self, policy: GovernancePolicy):
        self.policy = policy
    def prepare_context(self, records: list[ResourceRecord], query: str) -> list[dict]:
        terms = query.casefold().split()
        output = []
        for record in records:
            try:
                self.policy.approve_for_use(record)
            except Exception:
                continue
            haystack = (record.title + " " + record.description + " " +
                        " ".join(record.tags)).casefold()
            if all(term in haystack for term in terms):
                output.append({
                    "resource_id": record.resource_id,
                    "title": record.title,
                    "kind": record.kind,
                    "source": record.source,
                    "license_id": record.license_id,
                    "sha256": record.sha256,
                    "description": record.description,
                    "limitations": record.metadata.get("limitations", "")
                })
        return output
