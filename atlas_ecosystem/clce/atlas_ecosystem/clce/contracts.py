"""Shared data contracts for CLCE."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class ProjectStatus(str, Enum):
    ACTIVE = "active"
    TRANSFERRING = "transferring"
    ARCHIVED = "archived"
    SUSPENDED = "suspended"


class TransferStatus(str, Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    COMPLETED = "completed"
    REJECTED = "rejected"


@dataclass
class OperationResult:
    success: bool
    message: str
    data: dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=utc_now)


@dataclass
class Laboratory:
    laboratory_id: str
    name: str
    capabilities: list[str] = field(default_factory=list)
    active: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ProjectRecord:
    project_id: str
    name: str
    origin_lab: str
    current_lab: str
    status: ProjectStatus = ProjectStatus.ACTIVE
    version: int = 1
    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)
    metadata: dict[str, Any] = field(default_factory=dict)
