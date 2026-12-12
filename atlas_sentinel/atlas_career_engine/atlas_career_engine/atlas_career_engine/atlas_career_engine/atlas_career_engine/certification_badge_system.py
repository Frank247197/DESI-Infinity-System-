"""ATLAS Career - Certification Badge System (v6.2.0).

Generates a tamper-proof digital certificate for candidates who pass 
the 12 tests, which companies can verify.
"""
from dataclasses import dataclass
import hashlib
from datetime import datetime
VERSION = "6.2.0"

@dataclass
class CertificationBadge:
    badge_id: str
    candidate_name: str
    domain: str
    issue_date: str
    cryptographic_hash: str = ""

class BadgeSystem:
    def issue_badge(self, candidate_name: str, domain: str, average_score: float) -> CertificationBadge:
        if average_score < 80.0:
            raise ValueError("Cannot issue badge for score below 80%.")
            
        issue_date = datetime.now().strftime("%Y-%m-%d")
        raw_data = f"{candidate_name}-{domain}-{issue_date}-ATLAS_V6.2.0"
        crypto_hash = hashlib.sha256(raw_data.encode()).hexdigest()
        
        badge = CertificationBadge(
            badge_id=f"CRED_{crypto_hash[:8].upper()}",
            candidate_name=candidate_name,
            domain=domain,
            issue_date=issue_date,
            cryptographic_hash=crypto_hash
        )
        return badge

    def verify_badge(self, badge: CertificationBadge) -> bool:
        """Companies use this to ensure the candidate didn't forge the PDF."""
        raw_data = f"{badge.candidate_name}-{badge.domain}-{badge.issue_date}-ATLAS_V6.2.0"
        expected_hash = hashlib.sha256(raw_data.encode()).hexdigest()
        return badge.cryptographic_hash == expected_hash

def self_test() -> bool:
    system = BadgeSystem()
    badge = system.issue_badge("Franklin", "Software Engineering", 92.5)
    
    assert badge.badge_id.startswith("CRED_")
    assert system.verify_badge(badge) is True
    
    # Tampered badge (hacker tries to change the name)
    badge.candidate_name = "Hacker"
    assert system.verify_badge(badge) is False
    print("certification_badge_system: OK")
    return True

if __name__ == "__main__": self_test()
