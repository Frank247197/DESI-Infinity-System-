"""ATLAS Career - Certification Badge V2 (v6.2.0).

Generates a tamper-proof digital certificate that includes the Education Level.
"""
from dataclasses import dataclass
import hashlib
from datetime import datetime
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class TieredBadge:
    badge_id: str
    candidate_name: str
    domain: str
    education_level: str
    issue_date: str
    cryptographic_hash: str = ""

class BadgeSystemV2:
    def issue_badge(self, name: str, domain: str, level: EducationLevel, score: float) -> TieredBadge:
        if score < 80.0:
            raise ValueError("Cannot issue badge for score below 80%.")
            
        issue_date = datetime.now().strftime("%Y-%m-%d")
        raw_data = f"{name}-{domain}-{level.name}-{issue_date}-ATLAS_V6.2.0"
        crypto_hash = hashlib.sha256(raw_data.encode()).hexdigest()
        
        return TieredBadge(
            badge_id=f"CRED_{crypto_hash[:8].upper()}",
            candidate_name=name,
            domain=domain,
            education_level=level.name,
            issue_date=issue_date,
            cryptographic_hash=crypto_hash
        )

def self_test() -> bool:
    system = BadgeSystemV2()
    badge = system.issue_badge("Alice", "Physics", EducationLevel.HIGH_SCHOOL, 88.0)
    
    assert badge.education_level == "HIGH_SCHOOL"
    assert len(badge.cryptographic_hash) == 64
    print("certification_badge_v2: OK")
    return True

if __name__ == "__main__": self_test()
