import pytest
from desi_resource_intelligence.policy import GovernancePolicy
from desi_resource_intelligence.models import ResourceRecord, ReviewStatus
from desi_resource_intelligence.errors import PolicyError

def test_unreviewed_resource_not_usable():
    record = ResourceRecord("id", "title", "source", "ai_model", license_id="MIT")
    with pytest.raises(PolicyError):
        GovernancePolicy().approve_for_use(record)

def test_approved_known_license_is_usable():
    record = ResourceRecord("id", "title", "source", "ai_model",
                            license_id="MIT", status=ReviewStatus.APPROVED.value)
    GovernancePolicy().approve_for_use(record)
