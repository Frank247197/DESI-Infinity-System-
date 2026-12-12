ROLE_CAPABILITIES: dict[str, set[str]] = {
    "student": {"read_education", "run_simulation", "view_reference_ranges", "use_calculators"},
    "researcher": {"read_education", "run_simulation", "view_reference_ranges", "use_calculators", "query_literature", "publish_draft"},
    "educator": {"read_education", "run_simulation", "view_reference_ranges", "use_calculators", "manage_curriculum", "grade_osce"},
    "authorized_clinician": {"read_education", "run_simulation", "view_reference_ranges", "use_calculators", "query_literature", "review_deidentified_case"},
}


class MedicalPermissionGuard:
    def __init__(self):
        self.version = "V6.2.0"

    def authorize(self, role: str, capability: str, has_consent: bool = True) -> tuple[bool, str]:
        if not has_consent:
            return False, "Denied: explicit informed consent required."
        allowed = ROLE_CAPABILITIES.get(role, set())
        if capability not in allowed:
            return False, f"Denied: role '{role}' lacks capability '{capability}'."
        return True, "Authorized"
