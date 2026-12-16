from desi_resource_intelligence.ids import make_resource_id
from desi_resource_intelligence.models import ResourceCandidate, ResourceKind

def test_id_is_stable():
    c = ResourceCandidate("Genome Data", "NCBI", ResourceKind.GENOMICS_DATABASE,
                          source_url="https://example.org/data", version="1")
    assert make_resource_id(c) == make_resource_id(c)
