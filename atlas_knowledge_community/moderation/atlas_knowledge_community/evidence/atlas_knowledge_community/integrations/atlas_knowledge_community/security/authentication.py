"""ATLAS UKRC - Authentication (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class UserSession:
    user_id: str
    token: str
    is_active: bool = True

class AuthManager:
    def __init__(self) -> None:
        self.sessions = {}

    def login(self, user_id: str, password: str) -> str:
        if password == "secure_password":
            token = f"TOKEN_{user_id}_XYZ"
            self.sessions[token] = UserSession(user_id, token)
            return f"SUCCESS: Logged in. Token: {token}"
        return "ERROR: Invalid credentials."

    def verify_token(self, token: str) -> bool:
        return token in self.sessions and self.sessions[token].is_active

def self_test() -> bool:
    auth = AuthManager()
    res = auth.login("U1", "secure_password")
    token = res.split("Token: ")[1]
    
    assert auth.verify_token(token) is True
    assert auth.verify_token("FAKE_TOKEN") is False
    print("authentication: OK")
    return True

if __name__ == "__main__": self_test()
