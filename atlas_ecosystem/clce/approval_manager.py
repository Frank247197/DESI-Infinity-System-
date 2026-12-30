
"""Human approval workflow for CLCE operations."""

from datetime import datetime, timezone
from threading import RLock
from uuid import uuid4


class ApprovalManager:
    def __init__(self):
        self._requests = {}
        self._lock = RLock()

    def request(
        self,
        project_id: str,
        action: str,
        requested_by: str,
    ) -> dict:
        if not all([project_id, action, requested_by]):
            raise ValueError("Approval request details are incomplete.")

        approval_id = f"APR-{uuid4().hex[:12].upper()}"

        record = {
            "approval_id": approval_id,
            "project_id": project_id,
            "action": action,
            "requested_by": requested_by,
            "status": "pending",
            "reviewed_by": None,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "reviewed_at": None,
        }

        with self._lock:
            self._requests[approval_id] = record

        return dict(record)

    def decide(
        self,
        approval_id: str,
        reviewer: str,
        approved: bool,
    ) -> dict:
        if not reviewer:
            raise ValueError("Reviewer identity is required.")

        with self._lock:
            record = self._requests.get(approval_id)
            if record is None:
                raise KeyError("Approval request not found.")

            if record["status"] != "pending":
                raise ValueError("Approval has already been decided.")

            record["status"] = "approved" if approved else "rejected"
            record["reviewed_by"] = reviewer
            record["reviewed_at"] = datetime.now(
                timezone.utc
            ).isoformat()

            return dict(record)

    def is_approved(
        self,
        approval_id: str,
        project_id: str,
        requested_by: str,
    ) -> bool:
        with self._lock:
            record = self._requests.get(approval_id)
            return bool(
                record
                and record["project_id"] == project_id
                and record["requested_by"] == requested_by
                and record["status"] == "approved"
            )

    def get(self, approval_id: str) -> dict | None:
        with self._lock:
            record = self._requests.get(approval_id)
            return dict(record) if record else None
