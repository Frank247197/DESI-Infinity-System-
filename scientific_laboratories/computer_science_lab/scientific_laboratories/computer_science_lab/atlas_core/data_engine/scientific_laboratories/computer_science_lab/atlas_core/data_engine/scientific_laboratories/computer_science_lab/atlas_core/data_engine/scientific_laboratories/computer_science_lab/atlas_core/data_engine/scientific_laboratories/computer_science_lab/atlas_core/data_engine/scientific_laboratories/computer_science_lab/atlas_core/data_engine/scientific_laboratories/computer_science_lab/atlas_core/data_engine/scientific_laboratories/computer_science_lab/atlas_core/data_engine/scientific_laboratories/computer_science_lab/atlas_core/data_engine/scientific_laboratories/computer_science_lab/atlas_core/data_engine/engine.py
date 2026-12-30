
"""Unified ATLAS Data Engine."""

from .dataset import DataSet
from .query import DataQuery
from .validation import DatasetValidator
from .export import DataExporter


class DataEngine:
    def __init__(self):
        self._datasets = {}

    def create_dataset(self, name, schema=None):
        if name in self._datasets:
            raise ValueError(f"Dataset already exists: {name}")

        dataset = DataSet(name, schema)
        self._datasets[name] = dataset
        return dataset

    def get_dataset(self, name):
        if name not in self._datasets:
            raise KeyError(f"Dataset not found: {name}")

        return self._datasets[name]

    def delete_dataset(self, name):
        if name not in self._datasets:
            return False

        del self._datasets[name]
        return True

    def query(self, name):
        dataset = self.get_dataset(name)
        return DataQuery(dataset.all())

    def validate(self, name):
        dataset = self.get_dataset(name)

        if dataset.schema is None:
            raise ValueError("Dataset has no schema.")

        return DatasetValidator.validate(
            dataset.all(), dataset.schema
        )

    def export_json(self, name, destination):
        dataset = self.get_dataset(name)
        return DataExporter.export_json(
            dataset.all(), destination
        )

    def export_csv(self, name, destination, fields=None):
        dataset = self.get_dataset(name)
        return DataExporter.export_csv(
            dataset.all(), destination, fields
        )
