from collections import defaultdict
from .models import ResourceRecord

def duplicates_by_checksum(records: list[ResourceRecord]) -> dict[str, list[ResourceRecord]]:
    groups = defaultdict(list)
    for record in records:
        if record.sha256:
            groups[record.sha256].append(record)
    return {checksum: items for checksum, items in groups.items() if len(items) > 1}
