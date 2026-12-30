
"""Audit records for authorised cybersecurity range exercises."""

from datetime import datetime, timezone
import hashlib
import json


class CyberRangeAudit:
    def __init__(self):
        self.events = []
        self.last_hash = "0" * 64

    def record(self, exercise_id, actor, action, details=None):
        for value, label in (
            (exercise_id, "Exercise ID"),
            (actor, "Actor"),
            (action, "Action")
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{label} is required.")

        payload = {
            "exercise_id": exercise_id,
            "actor": actor,
            "action": action,
            "details": details or {},
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "previous_hash": self.last_hash
        }

        encoded = json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
            allow_nan=False
        ).encode("utf-8")

        event_hash = hashlib.sha256(encoded).hexdigest()
        entry = {
            "payload": payload,
            "event_hash": event_hash
        }

        self.events.append(entry)
        self.last_hash = event_hash
        return entry

    def verify(self):
        previous = "0" * 64

        for entry in self.events:
            payload = entry["payload"]

            if payload.get("previous_hash") != previous:
                return False

            encoded = json.dumps(
                payload, sort_keys=True, separators=(",", ":"),
                allow_nan=False
            ).encode("utf-8")

            calculated = hashlib.sha256(encoded).hexdigest()

            if calculated != entry.get("event_hash"):
                return False

            previous = calculated

        return previous == self.last_hash

    def export_records(self):
        return json.dumps(self.events, indent=2, sort_keys=True)
