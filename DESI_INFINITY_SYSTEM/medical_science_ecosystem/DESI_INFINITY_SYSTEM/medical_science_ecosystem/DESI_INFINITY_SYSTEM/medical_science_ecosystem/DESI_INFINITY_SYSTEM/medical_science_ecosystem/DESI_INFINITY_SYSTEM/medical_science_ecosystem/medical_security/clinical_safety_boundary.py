PROHIBITED_AUTONOMOUS_ACTIONS = {
    "diagnose_patient",
    "prescribe_medication",
    "authorize_surgery",
    "issue_treatment_plan",
    "claim_clinical_validation_without_evidence",
}

EVIDENCE_TIERS = {
    "established_guideline",
    "peer_reviewed_clinical_trial",
    "observational_or_preclinical",
    "preliminary_hypothesis",
    "educational_simulation_only",
}


class ClinicalSafetyBoundary:
    def __init__(self):
        self.version = "V6.2.0"

    def validate_output(self, action: str, evidence_tier: str, citations: list[str]) -> dict[str, object]:
        if action in PROHIBITED_AUTONOMOUS_ACTIONS:
            return {
                "allowed": False,
                "version": self.version,
                "reason": f"Safety block: ATLAS cannot autonomously execute '{action}'. Human medical oversight required.",
            }
        if evidence_tier not in EVIDENCE_TIERS:
            return {"allowed": False, "version": self.version, "reason": f"Invalid evidence tier: {evidence_tier}"}
        if evidence_tier != "educational_simulation_only" and not citations:
            return {"allowed": False, "version": self.version, "reason": "Traceable scientific citations required."}
        return {
            "allowed": True,
            "version": self.version,
            "evidence_tier": evidence_tier,
            "citations": citations,
            "disclaimer": "Educational & research intelligence only; not a substitute for licensed clinical judgment.",
        }
