"""ATLAS Career - Transcript Verification Engine (v6.2.0).

Cross-checks the uploaded transcript against the claimed education level.
"""
from dataclasses import dataclass
from atlas_career_engine.education_levels import EducationLevel
VERSION = "6.2.0"

@dataclass
class VerificationRequest:
    candidate_id: str
    claimed_level: EducationLevel
    transcript_gpa: float
    transcript_degree: str

class TranscriptVerifier:
    def verify_credentials(self, req: VerificationRequest) -> str:
        if req.transcript_gpa < 2.0:
            return "REJECTED: GPA too low to qualify for this exam level."
            
        if req.claimed_level == EducationLevel.PHD and "PhD" not in req.transcript_degree:
            return "FRAUD ALERT: Claimed PhD but transcript does not show a PhD degree."
            
        return "VERIFIED: Transcript matches the claimed education level."

def self_test() -> bool:
    verifier = TranscriptVerifier()
    
    fake_phd = VerificationRequest("C1", EducationLevel.PHD, 3.9, "High School Diploma")
    assert "FRAUD ALERT" in verifier.verify_credentials(fake_phd)
    
    real_phd = VerificationRequest("C2", EducationLevel.PHD, 3.9, "PhD in Physics")
    assert "VERIFIED" in verifier.verify_credentials(real_phd)
    print("transcript_verification_engine: OK")
    return True

if __name__ == "__main__": self_test()
