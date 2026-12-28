
"""Security identity records."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid


@dataclass
class IdentityRecord:
    username: str
    identity_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    active: bool = True
    roles: set = field(default_factory=set)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def __post_init__(self):
        if not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("Username must not be empty.")

        self.roles = set(self.roles)

    def add_role(self, role):
        self._validate_role(role)
        self.roles.add(role)

    def remove_role(self, role):
        self.roles.discard(role)

    def deactivate(self):
        self.active = False

    def activate(self):
        self.active = True

    @staticmethod
    def _validate_role(role):
        if not isinstance(role, str) or not role.strip():
            raise ValueError("Role must be a non-empty string.")
