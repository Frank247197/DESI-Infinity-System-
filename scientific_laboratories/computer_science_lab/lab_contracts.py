"""Shared result contracts used by laboratory components."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


@dataclass
class LabResult:
    operation: str
    status: str
    message: str = ""
    data: dict[str, Any] = field(default_factory=dict)
    result_id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def to_dict(self):
        return {
            "operation": self.operation,
            "status": self.status,
            "message": self.message,
            "data": self.data,
            "result_id": self.result_id,
            "timestamp": self.timestamp,
        }


@dataclass(frozen=True)
class ComponentHealth:
    component: str
    healthy: bool
    details: str = ""
