"""DESI Infinity System - ATLAS Firmware Integrity Checker (v6.2.0).

Before connecting to a student's board, it checks the firmware hash
to ensure it hasn't been modified by a virus.
"""
from dataclasses import dataclass
import hashlib
VERSION = "6.2.0"

@dataclass
class Firmware:
    firmware_id: str
    raw_code: str

class FirmwareIntegrityChecker:
    def __init__(self) -> None:
        # A database of known safe firmware hashes
        self.known_safe_hashes = [
            "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8" # 'password' for testing
        ]

    def verify_firmware(self, fw: Firmware) -> str:
        # Generate the hash of the incoming firmware
        fw_hash = hashlib.sha256(fw.raw_code.encode()).hexdigest()
        
        if fw_hash in self.known_safe_hashes:
            return "SAFE: Firmware signature matches known clean database. Allowing connection."
            
        return "BLOCKED: Unknown or modified firmware detected. Potential virus! Connection terminated."

def self_test() -> bool:
    checker = FirmwareIntegrityChecker()
    
    safe_fw = Firmware("FW_01", "password") # Matches the safe hash
    assert "SAFE" in checker.verify_firmware(safe_fw)
    
    virus_fw = Firmware("FW_02", "malicious_payload")
    assert "BLOCKED" in checker.verify_firmware(virus_fw)
    
    print("atlas_firmware_integrity_checker: OK")
    return True

if __name__ == "__main__": self_test()
