"""ATLAS UKRC - Notification Manager (v6.2.0)."""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Notification:
    user_id: str
    message: str
    is_read: bool = False

class NotificationManager:
    def __init__(self) -> None:
        self.notifications: List[Notification] = []

    def send(self, user_id: str, message: str) -> str:
        notif = Notification(user_id, message)
        self.notifications.append(notif)
        return f"SENT to {user_id}: {message}"

    def get_unread(self, user_id: str) -> List[Notification]:
        return [n for n in self.notifications if n.user_id == user_id and not n.is_read]

def self_test() -> bool:
    manager = NotificationManager()
    manager.send("U1", "You have a new answer!")
    manager.send("U1", "You got an upvote!")
    manager.send("U2", "Welcome!")
    
    assert len(manager.get_unread("U1")) == 2
    assert len(manager.get_unread("U2")) == 1
    print("notification_manager: OK")
    return True

if __name__ == "__main__": self_test()
