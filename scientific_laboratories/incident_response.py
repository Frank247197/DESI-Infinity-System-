
"""Incident response tracking and lifecycle management."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


VALID_SEVERITIES = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
VALID_STATES = {
    "OPEN", "INVESTIGATING", "CONTAINED",
    "RECOVERING", "CLOSED"
}


@dataclass
class Incident:
    incident_id: str
    title: str
    severity: str
    state: str = "OPEN"
    timeline: list = field(default_factory=list)


class IncidentResponse:
    TRANSITIONS = {
        "OPEN": {"INVESTIGATING", "CONTAINED"},
        "INVESTIGATING": {"CONTAINED", "CLOSED"},
        "CONTAINED": {"RECOVERING", "CLOSED"},
        "RECOVERING": {"CLOSED"},
        "CLOSED": set()
    }

    def __init__(self):
        self.incidents = {}

    def create(self, title, severity):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Incident title is required.")
        if severity not in VALID_SEVERITIES:
            raise ValueError("Invalid severity.")

        incident = Incident(
            incident_id=str(uuid4()),
            title=title.strip(),
            severity=severity
        )
        self.incidents[incident.incident_id] = incident
        self._record(incident, "Incident created.")
        return incident

    def _record(self, incident, message):
        incident.timeline.append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "state": incident.state,
            "message": message
        })

    def transition(self, incident_id, new_state, note=""):
        incident = self.get(incident_id)

        if new_state not in self.TRANSITIONS.get(incident.state, set()):
            raise ValueError(
                f"Transition from {incident.state} to {new_state} is not allowed."
            )

        incident.state = new_state
        self._record(incident, note or f"State changed to {new_state}.")
        return incident

    def get(self, incident_id):
        try:
            return self.incidents[incident_id]
        except KeyError:
            raise KeyError("Incident not found.") from None

    def list_incidents(self):
        return list(self.incidents.values())
