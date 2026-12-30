
"""Basic structured dataset query operations."""

class DataQuery:
    def __init__(self, records):
        self._records = list(records)

    def where(self, field, operator, expected):
        operations = {
            "eq": lambda a, b: a == b,
            "ne": lambda a, b: a != b,
            "gt": lambda a, b: a is not None and a > b,
            "gte": lambda a, b: a is not None and a >= b,
            "lt": lambda a, b: a is not None and a < b,
            "lte": lambda a, b: a is not None and a <= b,
            "contains": lambda a, b: b in a,
        }

        if operator not in operations:
            raise ValueError(f"Unsupported operator: {operator}")

        compare = operations[operator]
        self._records = [
            record for record in self._records
            if self._matches(record, field, compare, expected)
        ]

        return self

    @staticmethod
    def _matches(record, field, compare, expected):
        try:
            return compare(record.get(field), expected)
        except (TypeError, ValueError):
            return False

    def limit(self, count):
        if not isinstance(count, int) or count < 0:
            raise ValueError("Limit must be a non-negative integer.")

        self._records = self._records[:count]
        return self

    def execute(self):
        return list(self._records)
