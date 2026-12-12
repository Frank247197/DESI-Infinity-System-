"""ATLAS UKRC - Collaboration Manager (v6.2.0)."""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class ResearchProject:
    project_id: str
    title: str
    lead_researcher_id: str
    collaborators: List[str] = field(default_factory=list)

class CollaborationManager:
    def __init__(self) -> None:
        self.projects = {}

    def create_project(self, project: ResearchProject) -> str:
        self.projects[project.project_id] = project
        return f"CREATED: Project '{project.title}' led by {project.lead_researcher_id}."

    def invite_collaborator(self, project_id: str, researcher_id: str) -> str:
        if project_id not in self.projects:
            return "ERROR: Project not found."
            
        project = self.projects[project_id]
        if researcher_id in project.collaborators:
            return "ERROR: Already a collaborator."
            
        project.collaborators.append(researcher_id)
        return f"INVITED: {researcher_id} joined '{project.title}'."

def self_test() -> bool:
    manager = CollaborationManager()
    manager.create_project(ResearchProject("P1", "Quantum AI", "DrSmith"))
    assert "INVITED" in manager.invite_collaborator("P1", "DrJones")
    assert len(manager.projects["P1"].collaborators) == 1
    print("collaboration_manager: OK")
    return True

if __name__ == "__main__": self_test()
