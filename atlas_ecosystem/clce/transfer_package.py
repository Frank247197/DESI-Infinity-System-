
"""Creates and verifies portable CLCE transfer packages."""

from datetime import datetime, timezone
from .integrity import IntegrityManager
from .project_manifest import ProjectManifest
from .validation import CLCEValidator


class TransferPackage:
    def __init__(self):
        self.integrity = IntegrityManager()
        self.validator = CLCEValidator()

    def build(
        self,
        manifest: ProjectManifest,
        state: dict,
        provenance: list[dict] | None = None,
    ) -> dict:
        errors = self.validator.validate_transfer(manifest, state)

        if errors:
            raise ValueError(f"Transfer package rejected: {errors}")

        payload = {
            "package_schema": "1.0",
            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "manifest": manifest.to_dict(),
            "state": state,
            "provenance": provenance or [],
        }

        return self.integrity.create_record(payload)

    def verify(self, package: dict) -> bool:
        if not self.integrity.verify_record(package):
            return False

        payload = package["payload"]

        try:
            manifest = ProjectManifest(**payload["manifest"])
            errors = self.validator.validate_transfer(
                manifest,
                payload["state"],
            )
        except (KeyError, TypeError, ValueError):
            return False

        return not errors
