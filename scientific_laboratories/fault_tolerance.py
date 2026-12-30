
"""Fault tolerance, checkpoint metadata and bounded retry control."""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json


@dataclass(frozen=True)
class Checkpoint:
    checkpoint_id: str
    payload_hash: str
    created_at: str
    metadata: dict


class FaultTolerance:
    def __init__(self, max_retries=3):
        if (
            isinstance(max_retries, bool)
            or not isinstance(max_retries, int)
            or max_retries < 0
        ):
            raise ValueError("Maximum retries must be a non-negative integer.")

        self.max_retries = max_retries
        self.retry_counts = {}
        self.completed_keys = set()
        self.checkpoints = {}

    def create_checkpoint(self, checkpoint_id, payload, metadata=None):
        if not isinstance(checkpoint_id, str) or not checkpoint_id:
            raise ValueError("Checkpoint ID is required.")
        if checkpoint_id in self.checkpoints:
            raise ValueError("Checkpoint already exists.")

        encoded = json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
            allow_nan=False
        ).encode("utf-8")

        checkpoint = Checkpoint(
            checkpoint_id=checkpoint_id,
            payload_hash=hashlib.sha256(encoded).hexdigest(),
            created_at=datetime.now(timezone.utc).isoformat(),
            metadata=dict(metadata or {})
        )

        self.checkpoints[checkpoint_id] = checkpoint
        return checkpoint

    def verify_checkpoint(self, checkpoint_id, payload):
        if checkpoint_id not in self.checkpoints:
            raise KeyError("Checkpoint not found.")

        encoded = json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
            allow_nan=False
        ).encode("utf-8")

        current_hash = hashlib.sha256(encoded).hexdigest()
        return current_hash == self.checkpoints[checkpoint_id].payload_hash

    def request_retry(self, task_id):
        if not isinstance(task_id, str) or not task_id:
            raise ValueError("Task ID is required.")

        count = self.retry_counts.get(task_id, 0)
        if count >= self.max_retries:
            return {"approved": False, "attempts": count}

        self.retry_counts[task_id] = count + 1
        return {
            "approved": True,
            "attempts": self.retry_counts[task_id]
        }

    def mark_completed(self, idempotency_key):
        if not isinstance(idempotency_key, str) or not idempotency_key:
            raise ValueError("Idempotency key is required.")

        if idempotency_key in self.completed_keys:
            return False

        self.completed_keys.add(idempotency_key)
        return True
