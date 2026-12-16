from dataclasses import dataclass
from .errors import PolicyError
from .models import ResourceRecord, ReviewStatus

@dataclass
class GovernancePolicy:
    require_known_license: bool = True
    allow_network_downloads: bool = False
    max_download_bytes: int = 100 * 1024 * 1024
    allowed_statuses_for_use: tuple[str, ...] = (ReviewStatus.APPROVED.value,)

    def approve_for_use(self, record: ResourceRecord) -> None:
        if record.status not in self.allowed_statuses_for_use:
            raise PolicyError("Resource must be reviewed and approved before use.")
        if self.require_known_license and record.license_id.strip().lower() in {"", "unknown", "none"}:
            raise PolicyError("A verified license or documented permission is required.")
