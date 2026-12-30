"""Coordinates project identity, registration, state and continuity."""

from .contracts import OperationResult, ProjectStatus
from .project_identity import ProjectIdentity
from .project_manifest import ProjectManifest
from .project_registry import ProjectRegistry
from .laboratory_registry import LaboratoryRegistry
from .state_manager import ProjectStateManager
from .transfer_protocol import TransferProtocol, TransferRequest
from .provenance import ProvenanceLedger


class ContinuityEngine:
    def __init__(self):
        self.projects = ProjectRegistry()
        self.laboratories = LaboratoryRegistry()
        self.states = ProjectStateManager()
        self.provenance = ProvenanceLedger()
        self.transfers = TransferProtocol(self.laboratories)

    def create_project(
        self,
        name: str,
        origin_lab: str,
        actor: str = "system",
    ) -> OperationResult:
        if self.laboratories.get(origin_lab) is None:
            return OperationResult(False, "Origin laboratory is not registered.")

        identity = ProjectIdentity.create(name, origin_lab)
        record = self.projects.register(identity)

        self.states.save_state(identity.project_id, {})
        self.provenance.record(
            identity.project_id,
            "PROJECT_CREATED",
            actor,
            origin_lab,
            "Project identity registered.",
        )

        return OperationResult(
            True,
            "Project created.",
            {"project_id": record.project_id},
        )

    def transfer_project(
        self,
        project_id: str,
        destination_lab: str,
        actor: str = "system",
        required_capabilities: list[str] | None = None,
    ) -> OperationResult:
        record = self.projects.get(project_id)
        if record is None:
            return OperationResult(False, "Project not found.")

        if record.status != ProjectStatus.ACTIVE:
            return OperationResult(False, "Project is not available for transfer.")

        request = TransferRequest(
            project_id=project_id,
            source_lab=record.current_lab,
            destination_lab=destination_lab,
            required_capabilities=required_capabilities or [],
        )

        if not self.transfers.validate(request):
            return OperationResult(
                False,
                "Transfer validation failed.",
                {"errors": request.validation_errors},
            )

        self.states.create_snapshot(project_id)
        self.projects.set_status(project_id, ProjectStatus.TRANSFERRING)

        try:
            self.projects.update_location(project_id, destination_lab)
            self.projects.set_status(project_id, ProjectStatus.ACTIVE)
        except Exception as exc:
            self.projects.set_status(project_id, ProjectStatus.ACTIVE)
            return OperationResult(False, "Transfer could not be completed.", {
                "error": str(exc)
            })

        self.provenance.record(
            project_id,
            "LABORATORY_TRANSFER",
            actor,
            destination_lab,
            f"Transferred from {record.current_lab} to {destination_lab}.",
        )

        return OperationResult(
            True,
            "Project transfer completed.",
            {
                "project_id": project_id,
                "destination_lab": destination_lab,
                "transfer_id": request.transfer_id,
            },
        )

    def get_manifest(self, project_id: str) -> ProjectManifest:
        record = self.projects.get(project_id)
        if record is None:
            raise KeyError("Project not found.")

        return ProjectManifest(
            project_id=record.project_id,
            project_name=record.name,
            origin_lab=record.origin_lab,
            current_lab=record.current_lab,
            metadata={
                "status": record.status.value,
                "version": record.version,
            },
        )
