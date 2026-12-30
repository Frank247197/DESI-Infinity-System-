
"""Internal CLCE notification queue."""

from datetime import datetime, timezone
from threading import RLock
from uuid import uuid4
from copy import deepcopy


class NotificationManager:
    def __init__(self):
        self._notifications = {}
        self._lock = RLock()

    def send(
        self,
        recipient: str,
        project_id: str,
        message: str,
        category: str = "general",
    ) -> dict:
        if not all([recipient, project_id, message]):
            raise ValueError("Notification fields are required.")

        notification = {
            "notification_id": f"NTF-{uuid4().hex[:12].upper()}",
            "recipient": recipient,
            "project_id": project_id,
            "message": message,
            "category": category,
            "read": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        with self._lock:
            self._notifications.setdefault(
                recipient, []
            ).append(notification)

        return deepcopy(notification)

    def inbox(
        self,
        recipient: str,
        unread_only: bool = False,
    ) -> list[dict]:
        with self._lock:
            items = deepcopy(self._notifications.get(recipient, []))

        if unread_only:
            items = [item for item in items if not item["read"]]

        return items

    def mark_read(self, recipient: str, notification_id: str) -> bool:
        with self._lock:
            for item in self._notifications.get(recipient, []):
                if item["notification_id"] == notification_id:
                    item["read"] = True
                    return True
            return False
