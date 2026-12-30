
"""Project recovery using verified version snapshots."""

from copy import deepcopy
from .integrity import IntegrityManager


class RecoveryManager:
    def __init__(self, storage, version_control):
        self.storage = storage
        self.versions = version_control
        self.integrity = IntegrityManager()

    def checkpoint(
        self,
        project_id: str,
        state: dict,
        actor: str,
        message: str = "Recovery checkpoint",
    ) -> dict:
        record = self.versions.commit(
            project_id,
            state,
            actor,
            message,
        )

        protected = self.integrity.create_record(record)
        self.storage.save(
            f"recovery_{record['revision_id']}",
            protected,
        )
        return {
            "revision_id": record["revision_id"],
            "number": record["number"],
        }

    def recover(self, revision_id: str) -> dict:
        protected = self.storage.load(f"recovery_{revision_id}")

        if protected is None:
            raise FileNotFoundError("Recovery checkpoint not found.")

        if not self.integrity.verify_record(protected):
            raise ValueError("Recovery checkpoint integrity failure.")

        record = protected["payload"]
        return deepcopy(record["state"])
