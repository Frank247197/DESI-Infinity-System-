"""ATLAS Career - Candidate Broadcast Protocol (v6.2.0).

The LinkedIn-style engine. Broadcasts a certified candidate to every 
company on the network if no specific job was targeted.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class CertifiedProfile:
    candidate_id: str
    name: str
    domain: str
    lab_score: float
    theory_score: float
    is_broadcasted: bool = False

@dataclass
class CompanyInbox:
    company_id: str
    received_profiles: List[str] = field(default_factory=list)

class BroadcastProtocol:
    def __init__(self) -> None:
        self.company_network: List[CompanyInbox] = [
            CompanyInbox("Google"), CompanyInbox("Microsoft"), CompanyInbox("Tesla")
        ]

    def broadcast_candidate(self, profile: CertifiedProfile) -> str:
        if profile.theory_score < 80.0 or profile.lab_score < 80.0:
            return "REJECTED: Candidate did not pass the lab or theory threshold."
            
        # Broadcast to all companies
        for company in self.company_network:
            company.received_profiles.append(profile.candidate_id)
            
        profile.is_broadcasted = True
        return f"BROADCAST SUCCESS: {profile.name} (Score: {profile.theory_score}% Theory / {profile.lab_score}% Lab) sent to all {len(self.company_network)} companies."

def self_test() -> bool:
    broadcast = BroadcastProtocol()
    candidate = CertifiedProfile("C1", "Franklin", "AI Engineer", 95.0, 92.0)
    
    assert "BROADCAST SUCCESS" in broadcast.broadcast_candidate(candidate)
    assert candidate.candidate_id in broadcast.company_network[0].received_profiles
    print("candidate_broadcast_protocol: OK")
    return True

if __name__ == "__main__": self_test()
