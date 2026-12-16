"""Physics and chemistry catalogue.

Track units, methods, instrument metadata and reproducibility information.
"""
from ..models import ResourceRecord

KIND = "physics"
def select(records: list[ResourceRecord]) -> list[ResourceRecord]:
    return [record for record in records if record.kind in {
        "scientific_dataset"
    }]
