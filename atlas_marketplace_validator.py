"""DESI Infinity System - ATLAS Marketplace Validator (v6.2.0).

Scans and approves applications submitted by developers before they 
go live on the ATLAS App Marketplace.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class AppSubmission:
    app_id: str
    developer_id: str
    app_name: str
    code_signature: str
    permissions_required: List[str]

class MarketplaceValidator:
    def __init__(self) -> None:
        self.banned_permissions = ["read_all_sms", "root_access", "steal_credentials"]

    def validate_app(self, app: AppSubmission) -> str:
        # 1. Check Permissions
        for perm in app.permissions_required:
            if perm in self.banned_permissions:
                return f"REJECTED: App '{app.app_name}' requests malicious permission: {perm}."
                
        # 2. Check Code Signature (Simulated Malware Scan)
        if not app.code_signature.startswith("SIG_"):
            return "REJECTED: Invalid developer signature. Potential malware."
            
        return f"APPROVED: '{app.app_name}' passed security scans. Ready for marketplace."

def self_test() -> bool:
    validator = MarketplaceValidator()
    
    virus_app = AppSubmission("A1", "DEV1", "Free Money", "SIG_123", ["root_access"])
    assert "REJECTED" in validator.validate_app(virus_app)
    
    good_app = AppSubmission("A2", "DEV2", "Physics Calculator", "SIG_456", ["camera"])
    assert "APPROVED" in validator.validate_app(good_app)
    print("atlas_marketplace_validator: OK")
    return True

if __name__ == "__main__": self_test()
