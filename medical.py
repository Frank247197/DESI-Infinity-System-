"""Medical dataset catalogue.

Require lawful access, de-identification review and dataset-specific governance.
"""
from ..models import ResourceRecord

KIND = "medical"
def select(records: list[ResourceRecord]) -> list[ResourceRecord]:
    return [record for record in records if record.kind in {
        "medical_dataset"
    }]
