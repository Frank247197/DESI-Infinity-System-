
"""Laboratory session lifecycle manager."""

from .errors import SessionError
from .lab_registry import LabRegistry
from .laboratory_safety import LaboratorySafety
from .models import LabSession


class LabSessionManager:
    def __init__(
        self,
        registry: LabRegistry,
        safety: LaboratorySafety | None = None,
    ):
        self.registry = registry
        self.safety = safety or LaboratorySafety()
        self._sessions: dict[str, LabSession] = {}

    def start(
        self,
        student_id: str,
        lab_id: str,
        acknowledgements: set[str] | None = None,
        mode: str = "guided",
    ) -> LabSession:
        if not student_id.strip():
            raise ValueError("Student ID is required.")

        if mode not in {"manual", "guided", "ai_collaborative"}:
            raise ValueError("Unsupported laboratory mode.")

        lab = self.registry.get(lab_id)
        self.safety.validate_start(lab, acknowledgements)

        session = LabSession(
            student_id=student_id.strip(),
            lab_id=lab.lab_id,
            mode=mode,
        )
        self._sessions[session.session_id] = session
        return session

    def get(self, session_id: str) -> LabSession:
        try:
            return self._sessions[session_id]
        except KeyError:
            raise SessionError("Session not found.") from None

    def close(self, session_id: str) -> None:
        session = self.get(session_id)
        session.status = "closed"
