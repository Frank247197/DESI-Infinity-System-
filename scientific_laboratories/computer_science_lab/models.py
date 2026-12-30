"""Core ATLAS data models."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


@dataclass
class Project:
    name: str
    description: str = ""
    project_id: str = field(default_factory=lambda: str(uuid4()))
    version: int = 1
    status: str = "active"
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class LabSession:
    student_id: str
    laboratory: str
    session_id: str = field(default_factory=lambda: str(uuid4()))
    status: str = "active"
    started_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    results: list[dict[str, Any]] = field(default_factory=list)
