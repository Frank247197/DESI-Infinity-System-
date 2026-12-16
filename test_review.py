import pytest
from desi_resource_intelligence.registry import ResourceRegistry
from desi_resource_intelligence.models import ResourceCandidate, ResourceKind, ReviewStatus
from desi_resource_intelligence.review import set_review_status
from desi_resource_intelligence.errors import ValidationError

def test_cannot_approve_unknown_license(tmp_path):
    registry = ResourceRegistry(tmp_path / "catalogue.json")
    record = registry.register(ResourceCandidate("X", "Y", ResourceKind.AI_MODEL))
    with pytest.raises(ValidationError):
        set_review_status(registry, record.resource_id, ReviewStatus.APPROVED)
