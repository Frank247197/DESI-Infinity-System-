from desi_resource_intelligence.registry import ResourceRegistry
from desi_resource_intelligence.models import ResourceCandidate, ResourceKind

def test_register_and_get(tmp_path):
    registry = ResourceRegistry(tmp_path / "catalogue.json")
    candidate = ResourceCandidate("Dataset A", "Test", ResourceKind.SCIENTIFIC_DATASET,
                                  license_id="CC0-1.0")
    record = registry.register(candidate)
    assert registry.get(record.resource_id).title == "Dataset A"
    assert len(registry.list()) == 1

def test_duplicate_registration_is_idempotent(tmp_path):
    registry = ResourceRegistry(tmp_path / "catalogue.json")
    candidate = ResourceCandidate("Dataset A", "Test", ResourceKind.SCIENTIFIC_DATASET)
    first = registry.register(candidate)
    second = registry.register(candidate)
    assert first.resource_id == second.resource_id
    assert len(registry.list()) == 1
