from datetime import datetime, timezone


class VirtualTheatreManager:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.sessions: dict[str, dict[str, object]] = {}

    def create_session(self, session_id: str, specialty: str, trainee_role: str = "student") -> dict[str, object]:
        record = {
            "session_id": session_id,
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "specialty": specialty,
            "trainee_role": trainee_role,
            "mode": "educational_simulation_only",
            "clinical_authorization": False,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "steps_completed": [],
        }
        self.sessions[session_id] = record
        return record

    def log_step(self, session_id: str, step_name: str, notes: str = "") -> dict[str, object]:
        sess = self.sessions.get(session_id)
        if not sess:
            return {"version": self.version, "found": False, "session_id": session_id}
        steps = list(sess["steps_completed"])
        steps.append({"step": step_name, "notes": notes, "utc": datetime.now(timezone.utc).isoformat()})
        sess["steps_completed"] = steps
        return sess
