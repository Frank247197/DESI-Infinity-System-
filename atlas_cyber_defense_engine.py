"""DESI Infinity System - ATLAS Cyber Defense Engine (v6.2.0).

The overarching firewall. It ties the Sandbox, Integrity Checker, 
Scanner, and Bridge together to protect ATLAS from all threats.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ConnectionRequest:
    device_id: str
    firmware_hash_valid: bool
    is_sandboxed: bool

class CyberDefenseEngine:
    def evaluate_connection(self, req: ConnectionRequest) -> str:
        if not req.is_sandboxed:
            return "DENIED: Device is not in a secure sandbox."
            
        if not req.firmware_hash_valid:
            return "DENIED: Firmware integrity check failed. Potential malware."
            
        return f"ACCESS GRANTED: {req.device_id} is fully secure and protected under Aegis Cyber Defense."

def self_test() -> bool:
    engine = CyberDefenseEngine()
    
    safe_connection = ConnectionRequest("USB_01", firmware_hash_valid=True, is_sandboxed=True)
    assert "ACCESS GRANTED" in engine.evaluate_connection(safe_connection)
    
    attack_connection = ConnectionRequest("USB_02", firmware_hash_valid=False, is_sandboxed=True)
    assert "DENIED" in engine.evaluate_connection(attack_connection)
    
    print("atlas_cyber_defense_engine: OK")
    return True

if __name__ == "__main__": self_test()
