"""ATLAS Career - Exam Network Isolator (v6.2.0).

Blocks internet access, copy-paste, and external communication.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SystemAccess:
    candidate_id: str
    internet_enabled: bool
    clipboard_enabled: bool

class NetworkIsolator:
    def enforce_isolation(self, system: SystemAccess) -> str:
        system.internet_enabled = False
        system.clipboard_enabled = False
        return f"NETWORK ISOLATED: Internet and Clipboard disabled for {system.candidate_id}. You cannot copy answers or search Google."

    def check_violation(self, system: SystemAccess, action: str) -> str:
        if not system.internet_enabled and action == "browse_web":
            return "VIOLATION: Attempted internet access during a closed-book lab exam. Logged."
        if not system.clipboard_enabled and action == "paste":
            return "VIOLATION: Attempted to paste external code. Logged."
        return "SAFE."

def self_test() -> bool:
    isolator = NetworkIsolator()
    sys = SystemAccess("C1", True, True)
    
    assert "NETWORK ISOLATED" in isolator.enforce_isolation(sys)
    assert "VIOLATION" in isolator.check_violation(sys, "browse_web")
    assert "VIOLATION" in isolator.check_violation(sys, "paste")
    print("exam_network_isolator: OK")
    return True

if __name__ == "__main__": self_test()
