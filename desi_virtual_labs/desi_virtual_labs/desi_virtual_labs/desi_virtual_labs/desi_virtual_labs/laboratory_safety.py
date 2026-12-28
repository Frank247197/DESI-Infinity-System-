
"""Safety checks for virtual laboratory sessions."""

from .errors import SafetyViolation
from .models import LabDefinition


class LaboratorySafety:
    REQUIRED_ACKNOWLEDGEMENTS = {"read_safety_rules"}

    def validate_start(
        self,
        lab: LabDefinition,
        acknowledgements: set[str] | None = None,
    ) -> bool:
        acknowledgements = acknowledgements or set()

        missing = self.REQUIRED_ACKNOWLEDGEMENTS - acknowledgements
        if missing:
            raise SafetyViolation("Laboratory safety rules must be acknowledged.")

        if lab.requires_supervision and "supervisor_present" not in acknowledgements:
            raise SafetyViolation("A supervisor is required for this laboratory.")

        return True
