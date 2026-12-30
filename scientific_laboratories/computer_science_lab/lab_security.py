"""Defensive access control and security event handling."""

from dataclasses import dataclass
from datetime import datetime, timezone


PERMISSIONS = {
    "administrator": {
        "read", "write", "configure", "audit", "research"
    },
    "researcher": {"read", "write", "research"},
    "student": {"read", "research"},
    "auditor": {"read", "audit"},
}


@dataclass
class SecurityEvent:
    principal: str
    action: str
    allowed: bool
    timestamp: str


class AccessController:
    def __init__(self):
        self.events = []

    def authorize(self, role, action):
        allowed = action in PERMISSIONS.get(role, set())

        self.events.append(
            SecurityEvent(
                principal=role,
                action=action,
                allowed=allowed,
                timestamp=datetime.now(timezone.utc).isoformat(),
            )
        )

        return allowed

    def audit_events(self):
        return [
            {
                "principal": event.principal,
                "action": event.action,
                "allowed": event.allowed,
                "timestamp": event.timestamp,
            }
            for event in self.events
        ]
