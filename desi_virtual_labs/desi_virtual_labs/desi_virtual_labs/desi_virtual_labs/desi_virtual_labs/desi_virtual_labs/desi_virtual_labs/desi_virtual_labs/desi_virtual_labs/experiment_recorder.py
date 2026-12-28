
"""Experiment record storage."""

from .models import ExperimentRecord


class ExperimentRecorder:
    def __init__(self):
        self._records: dict[str, ExperimentRecord] = {}

    def save(self, record: ExperimentRecord) -> None:
        if record.record_id in self._records:
            raise ValueError("Experiment record already exists.")

        self._records[record.record_id] = record

    def get(self, record_id: str) -> ExperimentRecord:
        try:
            return self._records[record_id]
        except KeyError:
            raise KeyError("Experiment record not found.") from None

    def list_by_session(self, session_id: str) -> list[ExperimentRecord]:
        return [
            record for record in self._records.values()
            if record.session_id == session_id
        ]
