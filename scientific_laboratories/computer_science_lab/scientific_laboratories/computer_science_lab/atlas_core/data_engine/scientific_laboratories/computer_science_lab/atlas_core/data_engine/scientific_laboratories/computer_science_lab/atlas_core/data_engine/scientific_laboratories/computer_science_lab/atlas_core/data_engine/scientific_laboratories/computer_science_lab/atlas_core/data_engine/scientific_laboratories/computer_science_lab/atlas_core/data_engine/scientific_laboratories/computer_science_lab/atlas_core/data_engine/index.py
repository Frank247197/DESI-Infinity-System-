
"""In-memory field indexing for dataset lookup."""

from collections import defaultdict


class DataIndex:
    def __init__(self, field):
        if not isinstance(field, str) or not field.strip():
            raise ValueError("Index field is required.")

        self.field = field
        self._lookup = defaultdict(set)

    def build(self, records):
        self._lookup.clear()

        for record in records:
            value = record.get(self.field)
            self._lookup[self._key(value)].add(record["record_id"])

        return self

    def add(self, record):
        value = record.get("values", {}).get(self.field)
        self._lookup[self._key(value)].add(record["record_id"])

    def remove(self, record):
        value = record.get("values", {}).get(self.field)
        key = self._key(value)
        self._lookup[key].discard(record["record_id"])

        if not self._lookup[key]:
            self._lookup.pop(key, None)

    def find(self, value):
        return set(self._lookup.get(self._key(value), set()))

    @staticmethod
    def _key(value):
        return repr(value)
