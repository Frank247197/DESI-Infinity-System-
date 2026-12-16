from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any

class ResourceKind(str, Enum):
    PYTHON_PACKAGE = "python_package"
    AI_MODEL = "ai_model"
    MEDICAL_DATASET = "medical_dataset"
    GENOMICS_DATABASE = "genomics_database"
    SCIENTIFIC_DATASET = "scientific_dataset"
    PUBLICATION = "publication"
    EVALUATION_DATASET = "evaluation_dataset"
    SOFTWARE_TOOL = "software_tool"

class ReviewStatus(str, Enum):
    DISCOVERED = "discovered"
    NEEDS_REVIEW = "needs_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    QUARANTINED = "quarantined"

@dataclass
class ResourceCandidate:
    title: str
    source: str
    kind: ResourceKind
    description: str = ""
    source_url: str = ""
    license_id: str = "unknown"
    version: str = "unknown"
    metadata: dict[str, Any] = field(default_factory=dict)

@dataclass
class ResourceRecord:
    resource_id: str
    title: str
    source: str
    kind: str
    description: str = ""
    source_url: str = ""
    license_id: str = "unknown"
    version: str = "unknown"
    status: str = ReviewStatus.NEEDS_REVIEW.value
    local_path: str = ""
    sha256: str = ""
    size_bytes: int = 0
    tags: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> "ResourceRecord":
        return cls(**value)
