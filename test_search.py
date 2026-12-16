from desi_resource_intelligence.search import search_records
from desi_resource_intelligence.models import ResourceRecord

def test_search_matches_title_and_tags():
    records = [ResourceRecord("1", "Human genome reference", "NCBI", "genomics_database",
                              tags=["DNA"]), ResourceRecord("2", "Physics data", "Lab", "scientific_dataset")]
    assert [r.resource_id for r in search_records(records, "genome DNA")] == ["1"]
