"""Genomics resource catalogue.

Record assembly, annotation release, provenance and access terms.
"""
from ..models import ResourceRecord

KIND = "genomics"
def select(records: list[ResourceRecord]) -> list[ResourceRecord]:
    return [record for record in records if record.kind in {
        "genomics_database"
    }]
