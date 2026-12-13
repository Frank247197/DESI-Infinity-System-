from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_security.clinical_safety_boundary import ClinicalSafetyBoundary

SPECIALIZED_AGENTS = [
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
]


class MedicalAgentOrchestrator:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.agents = list(SPECIALIZED_AGENTS)
        self.safety = ClinicalSafetyBoundary()

    def route_task(self, agent_name: str, task_summary: str, evidence_tier: str, citations: list[str]) -> dict[str, object]:
        key = agent_name.strip().lower()
        if key not in self.agents:
            return {"system": self.system_name, "intelligence": self.intelligence, "version": self.version, "routed": False, "reason": f"Unknown agent '{agent_name}'"}
        gate = self.safety.validate_output(action="research_or_education_task", evidence_tier=evidence_tier, citations=citations)
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "routed": bool(gate["allowed"]),
            "agent": key,
            "task": task_summary,
            "governance": gate,
        }
