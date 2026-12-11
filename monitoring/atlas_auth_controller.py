"""DESI Infinity System - ATLAS Auth Controller (v6.2.0)."""
from dataclasses import dataclass
import hashlib
VERSION = "6.2.0"

@dataclass
class UserRegistration:
    email: str
    password: str
    full_name: str

class AuthController:
    def __init__(self) -> None:
        self.users_db = {} # Simulated database

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, user: UserRegistration) -> str:
        if user.email in self.users_db:
            return "ERROR: Email already registered."
            
        hashed_pw = self.hash_password(user.password)
        self.users_db[user.email] = {
            "name": user.full_name,
            "password": hashed_pw,
            "is_verified": False
        }
        return f"SUCCESS: User {user.full_name} created. Please verify your email."

    def verify_email(self, email: str) -> str:
        if email not in self.users_db:
            return "ERROR: User not found."
        self.users_db[email]["is_verified"] = True
        return "SUCCESS: Email verified. You can now log in."

def self_test() -> bool:
    auth = AuthController()
    user = UserRegistration("franklin@atlas.ai", "SecretPassword123", "Franklin Obunezi")
    
    assert "SUCCESS" in auth.register_user(user)
    assert "ERROR" in auth.register_user(user) # Duplicate
    assert "SUCCESS" in auth.verify_email("franklin@atlas.ai")
    assert auth.users_db["franklin@atlas.ai"]["is_verified"] is True
    print("atlas_auth_controller: OK")
    return True

if __name__ == "__main__": self_test()
