"""Append-only in-memory audit chain for laboratory operations."""

import hashlib
import json
from datetime import datetime, timezone


class AuditLedger:
    def __init__(self):
        self.records = []

    def append(self, event_type, payload):
        previous_hash = (
            self.records[-1]["record_hash"]
            if self.records else "GENESIS"
        )

        record = {
            "sequence": len(self.records) + 1,
            "event_type": event_type,
            "payload": payload,
            "previous_hash": previous_hash,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        encoded = json.dumps(
            record, sort_keys=True, separators=(",", ":"), default=str
        )

        record["record_hash"] = hashlib.sha256(
            encoded.encode("utf-8")
        ).hexdigest()

        self.records.append(record)
        return dict(record)

    def verify(self):
        previous_hash = "GENESIS"

        for expected_sequence, record in enumerate(self.records, 1):
            if record["sequence"] != expected_sequence:
                return False

            if record["previous_hash"] != previous_hash:
                return False

            content = {
                key: value
                for key, value in record.items()
                if key != "record_hash"
            }

            encoded = json.dumps(
                content, sort_keys=True,
                separators=(",", ":"), default=str
            )

            calculated = hashlib.sha256(
                encoded.encode("utf-8")
            ).hexdigest()

            if calculated != record["record_hash"]:
                return False

            previous_hash = record["record_hash"]

        return True

    def export(self):
        return [dict(record) for record in self.records]
