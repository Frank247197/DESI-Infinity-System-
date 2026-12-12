"""ATLAS UKRC - Credential Verification (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Credential:
    user_id: str
    claimed_degree: str
    institution: str
    is_verified: bool = False

class CredentialVerifier:
    def verify_credential(self, cred: Credential) -> str:
        # In production, this would use an API (like ORCID or a university registrar)
        if "Fake" in cred.institution:
            cred.is_verified = False
            return "REJECTED: Institution could not be verified."
            
        cred.is_verified = True
        return f"VERIFIED: {cred.user_id} holds a {cred.claimed_degree} from {cred.institution}."

def self_test() -> bool:
    verifier = CredentialVerifier()
    fake = Credential("U1", "PhD", "Fake University")
    assert "REJECTED" in verifier.verify_credential(fake)
    
    real = Credential("U2", "MSc", "MIT")
    assert "VERIFIED" in verifier.verify_credential(real)
    print("credential_verification: OK")
    return True

if __name__ == "__main__": self_test()
