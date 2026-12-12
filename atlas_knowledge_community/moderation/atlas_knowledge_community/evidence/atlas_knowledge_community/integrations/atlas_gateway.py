"""ATLAS UKRC - ATLAS Gateway (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class LabRequest:
    user_id: str
    lab_name: str
    topic: str

class AtlasGateway:
    def connect_to_lab(self, req: LabRequest) -> str:
        valid_labs = ["physics_lab", "chemistry_lab", "biology_lab", "computer_science_lab"]
        if req.lab_name not in valid_labs:
            return "ERROR: Laboratory not found."
            
        return f"CONNECTING: User {req.user_id} routed to {req.lab_name} for topic '{req.topic}'."

def self_test() -> bool:
    gateway = AtlasGateway()
    assert "CONNECTING" in gateway.connect_to_lab(LabRequest("U1", "physics_lab", "Quantum Mechanics"))
    assert "ERROR" in gateway.connect_to_lab(LabRequest("U1", "fake_lab", "Hacking"))
    print("atlas_gateway: OK")
    return True

if __name__ == "__main__": self_test()
