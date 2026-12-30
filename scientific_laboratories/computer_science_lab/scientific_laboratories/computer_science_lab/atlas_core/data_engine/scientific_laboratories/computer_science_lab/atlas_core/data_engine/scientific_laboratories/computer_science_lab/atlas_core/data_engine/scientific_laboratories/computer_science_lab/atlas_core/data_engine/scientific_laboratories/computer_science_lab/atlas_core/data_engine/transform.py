
"""Controlled dataset transformations."""

from copy import deepcopy


class DataTransformer:
    @staticmethod
    def select(records, fields):
        fields = set(fields)
        return [
            {key: deepcopy(value) for key, value in record.items()
             if key in fields}
            for record in records
        ]

    @staticmethod
    def rename(records, mapping):
        result = []

        for record in records:
            transformed = {}
            for key, value in record.items():
                transformed[mapping.get(key, key)] = deepcopy(value)
            result.append(transformed)

        return result

    @staticmethod
    def filter(records, predicate):
        if not callable(predicate):
            raise TypeError("Predicate must be callable.")

        return [
            deepcopy(record)
            for record in records
            if predicate(deepcopy(record))
        ]

    @staticmethod
    def sort(records, field, reverse=False):
        return sorted(
            deepcopy(list(records)),
            key=lambda item: (
                item.get(field) is None,
                item.get(field)
            ),
            reverse=reverse,
        )

    @staticmethod
    def distinct(records, field):
        seen = set()
        result = []

        for record in records:
            value = record.get(field)
            marker = repr(value)

            if marker not in seen:
                seen.add(marker)
                result.append(deepcopy(record))

        return result
