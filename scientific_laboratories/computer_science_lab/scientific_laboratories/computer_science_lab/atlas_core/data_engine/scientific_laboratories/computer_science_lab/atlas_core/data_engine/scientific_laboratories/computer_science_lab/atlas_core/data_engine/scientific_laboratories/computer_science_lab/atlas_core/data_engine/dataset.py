
"""Dataset collection and record management."""

from .records import DataRecord


class DataSet:
    def __init__(self, name, schema=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Dataset name is required.")

        self.name = name
        self.schema = schema
        self._records = {}

    def add(self, values):
        if self.schema:
            self.schema.validate_structure(values)

        record = DataRecord(values)

        if record.record_id in self._records:
            raise ValueError("Duplicate record identifier.")

        self._records[record.record_id] = record
        return record.record_id

    def get(self, record_id):
        record = self._records.get(record_id)
        return record.to_dict() if record else None

    def remove(self, record_id):
        return self._records.pop(record_id, None) is not None

    def all(self):
        return [record.to_dict() for record in self._records.values()]

    def count(self):
        return len(self._records)

    def clear(self):
        self._records.clear()
