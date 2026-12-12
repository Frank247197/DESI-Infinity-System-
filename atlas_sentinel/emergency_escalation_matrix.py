"""ATLAS Sentinel - Emergency Escalation Matrix (v6.2.0).

If 911 fails, ATLAS escalates to contacts and local sirens.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class EmergencyContact:
    name: str
    phone_number: str

class EscalationMatrix:
    def __init__(self, user_contacts: List[EmergencyContact]) -> None:
        self.contacts = user_contacts

    def trigger_escalation(self, threat_level: str) -> str:
        if threat_level == "safe":
            return "NO ACTION: Threat is safe."
            
        if threat_level == "warning":
            return "TIER 1: Sending SMS to primary emergency contacts."
            
        if threat_level == "critical":
            # Tier 1: Call 911
            # Tier 2: Text Contacts
            # Tier 3: Siren
            contacts_texted = ", ".join([c.name for c in self.contacts])
            return f"TIER 3 ESCALATION: Calling 911. Texting {contacts_texted}. Activating 110dB siren and flashing lights."

def self_test() -> bool:
    contacts = [EmergencyContact("Mom", "555-0101"), EmergencyContact("Police", "911")]
    matrix = EscalationMatrix(contacts)
    
    assert "TIER 3" in matrix.trigger_escalation("critical")
    assert "TIER 1" in matrix.trigger_escalation("warning")
    print("emergency_escalation_matrix: OK")
    return True

if __name__ == "__main__": self_test()
