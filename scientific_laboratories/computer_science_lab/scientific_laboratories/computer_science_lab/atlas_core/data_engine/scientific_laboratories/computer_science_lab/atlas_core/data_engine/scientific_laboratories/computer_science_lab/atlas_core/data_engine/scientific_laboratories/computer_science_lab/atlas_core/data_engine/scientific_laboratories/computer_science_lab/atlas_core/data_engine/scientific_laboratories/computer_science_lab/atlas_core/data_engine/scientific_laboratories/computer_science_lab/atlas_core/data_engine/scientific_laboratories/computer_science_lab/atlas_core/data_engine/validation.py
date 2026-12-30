
"""Dataset-level validation."""

class DatasetValidator:
    @staticmethod
    def validate(records, schema):
        issues = []

        for position, record in enumerate(records):
            values = record.get("values", record)

            try:
                schema.validate_structure(values)
            except (TypeError, ValueError) as error:
                issues.append({
                    "record_position": position,
                    "error": str(error),
                })
                continue

            for field, expected in schema.fields.items():
                if field not in values:
                    continue

                value = values[field]

                if not DatasetValidator._matches(value, expected):
                    issues.append({
                        "record_position": position,
                        "field": field,
                        "error": f"Expected {expected}.",
                    })

        return {
            "valid": not issues,
            "records_checked": len(records),
            "issues": issues,
        }

    @staticmethod
    def _matches(value, expected):
        checks = {
            "string": lambda v: isinstance(v, str),
            "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
            "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
            "boolean": lambda v: isinstance(v, bool),
            "object": lambda v: isinstance(v, dict),
            "array": lambda v: isinstance(v, list),
        }

        return checks[expected](value)
