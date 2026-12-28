
"""Core experiment creation and validation engine."""

from uuid import uuid4

from .errors import SessionError
from .models import ExperimentRecord, LabSession, Measurement


class ExperimentEngine:
    def run(
        self,
        session: LabSession,
        experiment_name: str,
        measurements: list[Measurement],
    ) -> ExperimentRecord:
        if session.status != "active":
            raise SessionError("Experiment requires an active session.")

        if not experiment_name.strip():
            raise ValueError("Experiment name is required.")

        if not measurements:
            raise ValueError("At least one measurement is required.")

        return ExperimentRecord(
            record_id=str(uuid4()),
            session_id=session.session_id,
            experiment_name=experiment_name.strip(),
            measurements=tuple(measurements),
        )
