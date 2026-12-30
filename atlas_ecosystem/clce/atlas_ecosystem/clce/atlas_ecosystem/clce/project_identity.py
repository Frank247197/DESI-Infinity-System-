"""Creates and validates permanent project identities."""

from dataclasses import dataclass, field
from uuid import uuid4
from datetime import datetime, timezone


@dataclass(frozen=True)
class ProjectIdentity:
    project_id: str
    name: str
    origin_lab: str
    created_at: str
    tags: tuple[str, ...] = field(default_factory=tuple)

    @classmethod
    def create(
        cls,
        name: str,
        origin_lab: str,
        tags: tuple[str, ...] = (),
    ) -> "ProjectIdentity":
        if not name.strip() or not origin_lab.strip():
            raise ValueError("Project name and origin laboratory are required.")

        return cls(
            project_id=f"ATL-{uuid4().hex.upper()}",
            name=name.strip(),
            origin_lab=origin_lab.strip(),
            created_at=datetime.now(timezone.utc).isoformat(),
            tags=tags,
        )

    def validate(self) -> bool:
        return bool(
            self.project_id.startswith("ATL-")
            and self.name.strip()
            and self.origin_lab.strip()
        )
