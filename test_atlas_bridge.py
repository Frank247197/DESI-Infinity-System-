from desi_resource_intelligence.retrieval.atlas_bridge import AtlasResourceBridge
from desi_resource_intelligence.policy import GovernancePolicy
from desi_resource_intelligence.models import ResourceRecord, ReviewStatus

def test_atlas_bridge_only_returns_approved_resources():
    approved = ResourceRecord("r1", "Genome reference", "NCBI", "genomics_database",
                              license_id="CC0-1.0", status=ReviewStatus.APPROVED.value)
    pending = ResourceRecord("r2", "Genome draft", "unknown", "genomics_database",
                             license_id="CC0-1.0")
    result = AtlasResourceBridge(GovernancePolicy()).prepare_context([approved, pending], "genome")
    assert [item["resource_id"] for item in result] == ["r1"]
