from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_system_registry import MedicalSystemRegistry
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_permissions import MedicalPermissionGuard
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_audit_logger import MedicalAuditLogger
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_security.clinical_safety_boundary import ClinicalSafetyBoundary


class MedicalMasterController:
    def __init__(self):
        self.version = "V6.2.0"
        self.registry = MedicalSystemRegistry()
        self.permissions = MedicalPermissionGuard()
        self.safety = ClinicalSafetyBoundary()
        self.audit = MedicalAuditLogger()

    def dispatch(self, role: str, capability: str, domain: str, action: str, evidence_tier: str, citations: list[str], has_consent: bool = True) -> dict[str, object]:
        ok, perm_msg = self.permissions.authorize(role=role, capability=capability, has_consent=has_consent)
        if not ok:
            self.audit.record(role, action, domain, evidence_tier, {"status": "permission_denied", "reason": perm_msg})
            return {"status": "blocked", "version": self.version, "reason": perm_msg}

        safety_res = self.safety.validate_output(action=action, evidence_tier=evidence_tier, citations=citations)
        if not safety_res["allowed"]:
            self.audit.record(role, action, domain, evidence_tier, {"status": "safety_blocked", "reason": safety_res["reason"]})
            return {"status": "blocked", "version": self.version, "reason": safety_res["reason"]}

        self.audit.record(role, action, domain, evidence_tier, {"status": "approved", "citations": citations})
        return {"status": "approved", "version": self.version, "domain": domain, "safety": safety_res}
