"""Python package catalogue.

Packages are metadata entries; install only reviewed dependencies.
"""
from ..models import ResourceRecord

KIND = "python"
def select(records: list[ResourceRecord]) -> list[ResourceRecord]:
    return [record for record in records if record.kind in {
        "python_package"
    }]
