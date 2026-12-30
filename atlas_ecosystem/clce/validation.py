
"""Validation of project manifests and transferable state."""

from typing import Any
from .project_manifest import ProjectManifest


class CLCEValidator:
    REQUIRED_STATE_FIELDS = {"project_id", "data"}

    @staticmethod
    def validate_manifest(manifest: ProjectManifest) -> list[str]:
        errors = []

        if not isinstance(manifest, ProjectManifest):
            return ["Invalid manifest object."]

        if not manifest.project_id.strip():
            errors.append("Project ID is missing.")

        if not manifest.project_name.strip():
            errors.append("Project name is missing.")

        if not manifest.origin_lab.strip():
            errors.append("Origin laboratory is missing.")

        if not manifest.current_lab.strip():
            errors.append("Current laboratory is missing.")

        if manifest.schema_version != "1.0":
            errors.append("Unsupported manifest schema version.")

        return errors

    @classmethod
    def validate_state(cls, state: Any) -> list[str]:
        if not isinstance(state, dict):
            return ["Project state must be a dictionary."]

        errors = []
        for field in cls.REQUIRED_STATE_FIELDS:
            if field not in state:
                errors.append(f"Missing state field: {field}")

        return errors

    @classmethod
    def validate_transfer(
        cls,
        manifest: ProjectManifest,
        state: dict,
    ) -> list[str]:
        errors = cls.validate_manifest(manifest)
        errors.extend(cls.validate_state(state))

        if (
            isinstance(state, dict)
            and state.get("project_id") != manifest.project_id
        ):
            errors.append("Project identity mismatch.")

        return errors
