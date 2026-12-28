
"""Core data models for DESI Virtual Labs."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(frozen=True)
class LabDefinition:
    lab_id: str
    name: str
    category: str
    description: str = ""
    safety_level: str = "standard"
    requires_supervision: bool = False


@dataclass
class LabSession:
    student_id: str
    lab_id: str
    mode: str = "guided"
    session_id: str = field(default_factory=lambda: str(uuid4()))
    status: str = "active"
    started_at: datetime = field(default_factory=utc_now)


@dataclass(frozen=True)
class Measurement:
    name: str
    value: float
    unit: str
    uncertainty: float = 0.0


@dataclass(frozen=True)
class ExperimentRecord:
    record_id: str
    session_id: str
    experiment_name: str
    measurements: tuple[Measurement, ...]
    created_at: datetime = field(default_factory=utc_now)
