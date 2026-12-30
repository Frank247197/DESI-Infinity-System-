
"""Structured dataset schema definitions."""

class DataSchema:
    ALLOWED_TYPES = {
        "string", "integer", "number", "boolean", "object", "array"
    }

    def __init__(self, fields, required=None):
        if not isinstance(fields, dict) or not fields:
            raise ValueError("Schema fields must be a non-empty dictionary.")

        for name, field_type in fields.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Field names must be non-empty strings.")
            if field_type not in self.ALLOWED_TYPES:
                raise ValueError(f"Unsupported field type: {field_type}")

        self.fields = dict(fields)
        self.required = set(required or [])

        unknown = self.required - self.fields.keys()
        if unknown:
            raise ValueError(f"Unknown required fields: {sorted(unknown)}")

    def describe(self):
        return {
            "fields": dict(self.fields),
            "required": sorted(self.required),
        }

    def validate_structure(self, record):
        if not isinstance(record, dict):
            raise TypeError("Record must be a dictionary.")

        missing = self.required - record.keys()
        unknown = record.keys() - self.fields.keys()

        if missing:
            raise ValueError(f"Missing fields: {sorted(missing)}")
        if unknown:
            raise ValueError(f"Unknown fields: {sorted(unknown)}")

        return True
