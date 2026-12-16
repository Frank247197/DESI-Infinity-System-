from .models import ResourceRecord

def search_records(records: list[ResourceRecord], query: str) -> list[ResourceRecord]:
    terms = [part.casefold() for part in query.split() if part.strip()]
    if not terms:
        return records[:]
    def haystack(record):
        return " ".join([record.title, record.description, record.source,
                         record.kind, " ".join(record.tags)]).casefold()
    return [record for record in records if all(term in haystack(record) for term in terms)]
