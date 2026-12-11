"""DESI Infinity System - ATLAS Database Models (v6.2.0)."""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class UserAccount:
    user_id: str
    email: str
    hashed_password: str
    role: str = "student" # student, doctor, admin
    is_active: bool = True

@dataclass
class ChatHistory:
    chat_id: str
    user_id: str
    messages: List[Dict[str, str]] = field(default_factory=list)

class DatabaseManager:
    def __init__(self) -> None:
        self.users: Dict[str, UserAccount] = {}
        self.histories: Dict[str, ChatHistory] = {}

    def create_user(self, user: UserAccount) -> str:
        if user.user_id in self.users:
            return "ERROR: User already exists."
        self.users[user.user_id] = user
        return f"SUCCESS: User {user.email} created."

    def save_chat_message(self, chat_id: str, role: str, text: str) -> str:
        if chat_id not in self.histories:
            self.histories[chat_id] = ChatHistory(chat_id, "unknown")
        
        self.histories[chat_id].messages.append({"role": role, "text": text})
        return "SAVED: Message added to history."

def self_test() -> bool:
    db = DatabaseManager()
    user = UserAccount("U1", "franklin@atlas.ai", "secure_hash")
    assert "SUCCESS" in db.create_user(user)
    
    assert "SAVED" in db.save_chat_message("C1", "user", "Hello ATLAS")
    assert len(db.histories["C1"].messages) == 1
    print("atlas_database_models: OK")
    return True

if __name__ == "__main__": self_test()
