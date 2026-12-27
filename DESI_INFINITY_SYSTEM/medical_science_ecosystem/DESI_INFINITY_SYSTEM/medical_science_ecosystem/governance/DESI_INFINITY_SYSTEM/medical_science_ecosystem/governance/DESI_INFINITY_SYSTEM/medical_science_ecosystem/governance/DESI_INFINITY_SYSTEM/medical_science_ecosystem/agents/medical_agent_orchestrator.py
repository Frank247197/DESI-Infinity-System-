"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Lightweight coordinator for specialized medical research and laboratory agents.
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AgentDescriptor:
    agent_id: str
    domain: str
    simulation_only: bool = True


@dataclass
class MedicalAgentOrchestrator:
    agents: Dict[str, AgentDescriptor] = field(default_factory=dict)

    def register_agent(self, agent_id: str, domain: str) -> None:
        self.agents[agent_id] = AgentDescriptor(agent_id=agent_id, domain=domain, simulation_only=True)

    def route_task(self, domain: str) -> List[str]:
        target = domain.strip().lower()
        return [aid for aid, meta in self.agents.items() if meta.domain.lower() == target]

    def status(self) -> Dict[str, object]:
        return {
            "system": "DESI∞ INFINITY SYSTEM V6.2.0",
            "provider": "ATLAS Medical Intelligence",
            "registered_count": len(self.agents),
            "agents": sorted(self.agents.keys()),
        }
