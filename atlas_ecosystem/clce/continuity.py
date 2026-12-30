"""ATLAS Cross-Laboratory Continuity Engine."""

from datetime import datetime, timezone


class ContinuityEngine:
    def __init__(self, storage):
        self.storage = storage

    def checkpoint(self, project_id, state):
        if not project_id:
            raise ValueError("Project ID required.")

        record = {
            "project_id": project_id,
            "state": state,
            "saved_at": datetime.now(timezone.utc).isoformat(),
        }

        return self.storage.save(
            "checkpoint_" + project_id,
            record,
        )

    def restore(self, project_id):
        return self.storage.load("checkpoint_" + project_id)

    def transfer(self, project_id, destination):
        checkpoint = self.restore(project_id)

        if checkpoint is None:
            raise FileNotFoundError("Project checkpoint not found.")

        checkpoint["destination"] = destination
        checkpoint["transferred_at"] = (
            datetime.now(timezone.utc).isoformat()
        )

        self.storage.save("transfer_" + project_id, checkpoint)

        return checkpoint

    def audit(self, project_id):
        checkpoint = self.restore(project_id)

        return {
            "project_id": project_id,
            "checkpoint_exists": checkpoint is not None,
            "valid": isinstance(checkpoint, dict),
        }
