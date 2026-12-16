from .models import ResourceRecord, ReviewStatus
from .registry import ResourceRegistry
from .errors import ValidationError

def set_review_status(registry: ResourceRegistry, resource_id: str, status: ReviewStatus,
                      reviewer_note: str = "") -> ResourceRecord:
    record = registry.get(resource_id)
    if status == ReviewStatus.APPROVED and record.license_id.lower() in {"unknown", "none", ""}:
        raise ValidationError("Cannot approve a resource with an unknown license.")
    record.status = status.value
    record.metadata["review_note"] = reviewer_note
    registry.update(record)
    return record
