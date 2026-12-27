from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_security.clinical_safety_boundary import ClinicalSafetyBoundary
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_security.medical_audit_logger import MedicalAuditLogger

SPECIALIZED_AGENTS: tuple[str, ...] = (
    "laboratory_agent",
    "hematology_agent",
    "pathology_agent",
    "anatomy_agent",
    "surgical_research_agent",
    "neuroscience_agent",
    "genetics_agent",
    "pharmacology_agent",
    "nanomedicine_agent",
    "imaging_agent",
    "journal_agent",
    "evidence_agent",
    "statistics_agent",
    "education_agent",
    "medical_safety_agent",
)


class MedicalAgentOrchestrator:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.agents = list(SPECIALIZED_AGENTS)
        self.boundary = ClinicalSafetyBoundary()
        self.audit_logger = MedicalAuditLogger()

    def dispatch(
        self,
        agent_name: str,
        task: str,
        evidence_tier: str = "educational_simulation_only",
        citations: list[str] | None = None,
    ) -> dict[str, object]:
        cite_list = list(citations or [])
        normalized_agent = (agent_name or "").strip().lower()
        known = normalized_agent in self.agents
        gate = self.boundary.validate_output(
            action=f"agent:{normalized_agent}:{task[:40]}",
            evidence_tier=evidence_tier,
            citations=cite_list,
        )
        self.audit_logger.record(
            actor=normalized_agent or "unknown_agent",
            action="dispatch_task",
            detail=f"known={known}; allowed={gate['allowed']}; task={task[:80]}",
        )
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "agent": normalized_agent,
            "agent_registered": known,
            "task": task,
            "safety_gate": gate,
            "clinical_authorization": False,
        }
