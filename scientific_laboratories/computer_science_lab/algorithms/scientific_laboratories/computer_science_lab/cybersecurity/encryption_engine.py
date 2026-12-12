"""ATLAS CS Lab - Encryption Engine (v6.2.0)."""
import hashlib
VERSION = "6.2.0"

class EncryptionEngine:
    @staticmethod
    def hash_sha256(data: str) -> str:
        return hashlib.sha256(data.encode()).hexdigest()

    @staticmethod
    def verify_hash(data: str, target_hash: str) -> bool:
        return EncryptionEngine.hash_sha256(data) == target_hash

def self_test() -> bool:
    text = "ATLAS_SECURE_2024"
    hashed = EncryptionEngine.hash_sha256(text)
    
    assert len(hashed) == 64
    assert EncryptionEngine.verify_hash(text, hashed) is True
    assert EncryptionEngine.verify_hash("Wrong_Password", hashed) is False
    print("encryption_engine: OK")
    return True

if __name__ == "__main__": self_test()
