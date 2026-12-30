
"""Audits project continuity and identifies inconsistencies."""

from .validation import CLCEValidator


class ContinuityAuditor:
    def __init__(
        self,
        project_registry,
        state_manager,
        provenance_ledger,
    ):
        self.projects = project_registry
        self.states = state_manager
        self.provenance = provenance_ledger
        self.validator = CLCEValidator()

    def audit(self, project_id: str) -> dict:
        errors = []
        warnings = []

        record = self.projects.get(project_id)

        if record is None:
            return {
                "project_id": project_id,
                "passed": False,
                "errors": ["Project is not registered."],
                "warnings": [],
            }

        state = self.states.get_state(project_id)

        if state is None:
            errors.append("Project state is missing.")
        else:
            if (
                "project_id" in state
                and state["project_id"] != project_id
            ):
                errors.append("State project identity mismatch.")

        if not self.provenance.history(project_id):
            warnings.append("No provenance entries are recorded.")

        if not record.origin_lab:
            errors.append("Origin laboratory is missing.")

        if not record.current_lab:
            errors.append("Current laboratory is missing.")

        if record.version < 1:
            errors.append("Invalid project version.")

        return {
            "project_id": project_id,
            "passed": not errors,
            "errors": errors,
            "warnings": warnings,
            "current_lab": record.current_lab,
            "version": record.version,
        }
