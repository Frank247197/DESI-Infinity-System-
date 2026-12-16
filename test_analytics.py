from desi_resource_intelligence.analytics import inventory_summary
from desi_resource_intelligence.models import ResourceRecord

def test_inventory_summary_counts_resources():
    records = [ResourceRecord("1", "A", "X", "ai_model", size_bytes=10),
               ResourceRecord("2", "B", "Y", "publication", size_bytes=20)]
    summary = inventory_summary(records)
    assert summary["total"] == 2
    assert summary["total_bytes"] == 30
