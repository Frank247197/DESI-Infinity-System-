from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_security.clinical_safety_boundary import (
    ALLOWED_EVIDENCE_TIERS,
    ClinicalSafetyBoundary,
)


class EvidenceVerifier:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.boundary = ClinicalSafetyBoundary()

    def verify_claim(self, claim: str, evidence_tier: str, citations: list[str]) -> dict[str, object]:
        normalized_tier = (evidence_tier or "").strip().lower()
        tier_valid = normalized_tier in ALLOWED_EVIDENCE_TIERS
        boundary_result = self.boundary.validate_output(
            action=f"verify_claim:{claim[:60]}",
            evidence_tier=normalized_tier,
            citations=citations,
        )
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "claim": claim,
            "evidence_tier": normalized_tier,
            "tier_valid": tier_valid,
            "citations_count": len(citations),
            "traceable": len(citations) > 0,
            "allowed": boundary_result["allowed"],
            "clinical_authorization": False,
        }
