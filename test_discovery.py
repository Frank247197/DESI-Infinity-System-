import json
from desi_resource_intelligence.discovery.local_catalog import LocalCatalogProvider
from desi_resource_intelligence.discovery.types import DiscoveryQuery

def test_local_provider_returns_metadata_candidates(tmp_path):
    path = tmp_path / "sources.json"
    path.write_text(json.dumps([{"title":"Human Genome Reference","kind":"genomics_database",
                                 "source":"curated","license_id":"CC0-1.0"}]))
    provider = LocalCatalogProvider(path)
    results = provider.search(DiscoveryQuery("genome"))
    assert len(results) == 1
    assert results[0].title == "Human Genome Reference"
