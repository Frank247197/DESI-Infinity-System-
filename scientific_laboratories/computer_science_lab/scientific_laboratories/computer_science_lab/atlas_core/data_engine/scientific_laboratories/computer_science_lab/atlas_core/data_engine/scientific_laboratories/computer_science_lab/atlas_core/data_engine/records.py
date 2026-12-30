
"""Individual structured data records."""

from copy import deepcopy
from datetime import datetime, timezone
import uuid


class DataRecord:
    def __init__(self, values, record_id=None):
        if not isinstance(values, dict):
            raise TypeError("Record values must be a dictionary.")

        self.record_id = record_id or str(uuid.uuid4())
        self.values = deepcopy(values)
        self.created_at = datetime.now(timezone.utc).isoformat()
        self.updated_at = self.created_at

    def get(self, field, default=None):
        return deepcopy(self.values.get(field, default))

    def set(self, field, value):
        if not isinstance(field, str) or not field.strip():
            raise ValueError("Field name must not be empty.")

        self.values[field] = deepcopy(value)
        self.updated_at = datetime.now(timezone.utc).isoformat()

    def remove(self, field):
        if field not in self.values:
            return False

        del self.values[field]
        self.updated_at = datetime.now(timezone.utc).isoformat()
        return True

    def to_dict(self):
        return {
            "record_id": self.record_id,
            "values": deepcopy(self.values),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
