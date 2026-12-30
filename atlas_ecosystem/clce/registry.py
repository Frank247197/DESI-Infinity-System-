"""ATLAS project and laboratory registries."""

from dataclasses import asdict
from models import Project, LabSession
from validation import validate_project, validate_lab_name


class ProjectRegistry:
    def __init__(self, storage):
        self.storage = storage

    def create(self, name, description=""):
        project = Project(name=name, description=description)
        data = asdict(project)

        validate_project(data)
        self.storage.save("project_" + project.project_id, data)

        return project

    def get(self, project_id):
        data = self.storage.load("project_" + project_id)

        if data is None:
            return None

        return Project(**data)


class LabRegistry:
    def __init__(self):
        self.sessions = {}

    def start(self, student_id, laboratory):
        validate_lab_name(laboratory)

        if not student_id:
            raise ValueError("Student identity is required.")

        session = LabSession(
            student_id=student_id,
            laboratory=laboratory,
        )

        self.sessions[session.session_id] = session
        return session

    def close(self, session_id):
        session = self.sessions.get(session_id)

        if session is None:
            return False

        session.status = "closed"
        return True
