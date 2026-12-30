
"""Controlled project transfer orchestration."""

from .contracts import ProjectStatus


class TransferManager:
    def __init__(
        self,
        project_registry,
        transfer_protocol,
        state_manager,
        provenance,
        approval_manager=None,
    ):
        self.projects = project_registry
        self.protocol = transfer_protocol
        self.states = state_manager
        self.provenance = provenance
        self.approvals = approval_manager

    def transfer(
        self,
        project_id: str,
        destination_lab: str,
        actor: str,
        required_capabilities: list[str] | None = None,
        approval_id: str | None = None,
    ) -> dict:
        record = self.projects.get(project_id)

        if record is None:
            raise KeyError("Project not found.")

        if record.status != ProjectStatus.ACTIVE:
            raise ValueError("Project is not active.")

        source_lab = record.current_lab

        if source_lab == destination_lab:
            raise ValueError("Project is already in this laboratory.")

        request = self.protocol.__class__.__module__
        del request  # Protocol is used through its validation interface.

        from .transfer_protocol import TransferRequest

        transfer_request = TransferRequest(
            project_id=project_id,
            source_lab=source_lab,
            destination_lab=destination_lab,
            required_capabilities=required_capabilities or [],
        )

        if not self.protocol.validate(transfer_request):
            raise ValueError(
                f"Transfer rejected: {transfer_request.validation_errors}"
            )

        if self.approvals is not None:
            if not approval_id or not self.approvals.is_approved(
                approval_id, project_id, actor
            ):
                raise PermissionError("Human transfer approval is required.")

        snapshot = self.states.create_snapshot(project_id)

        self.projects.set_status(
            project_id, ProjectStatus.TRANSFERRING
        )

        try:
            self.projects.update_location(project_id, destination_lab)
            self.projects.set_status(project_id, ProjectStatus.ACTIVE)

            self.provenance.record(
                project_id,
                "LABORATORY_TRANSFER",
                actor,
                destination_lab,
                f"Transferred from {source_lab} to {destination_lab}.",
            )

        except Exception:
            self.states.restore_snapshot(project_id, -1)
            self.projects.set_status(project_id, ProjectStatus.ACTIVE)
            raise

        return {
            "project_id": project_id,
            "source_lab": source_lab,
            "destination_lab": destination_lab,
            "snapshot_created": bool(snapshot),
            "status": "completed",
        }
