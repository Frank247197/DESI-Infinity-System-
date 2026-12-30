"""Validates and coordinates safe inter-laboratory transfers."""

from dataclasses import dataclass, field
from uuid import uuid4
from .contracts import TransferStatus


@dataclass
class TransferRequest:
    project_id: str
    source_lab: str
    destination_lab: str
    required_capabilities: list[str] = field(default_factory=list)
    transfer_id: str = field(
        default_factory=lambda: f"TR-{uuid4().hex[:12].upper()}"
    )
    status: TransferStatus = TransferStatus.PENDING
    validation_errors: list[str] = field(default_factory=list)


class TransferProtocol:
    def __init__(self, laboratory_registry):
        self.laboratories = laboratory_registry

    def validate(self, request: TransferRequest) -> bool:
        request.validation_errors.clear()

        if request.source_lab == request.destination_lab:
            request.validation_errors.append(
                "Source and destination laboratories are identical."
            )

        source = self.laboratories.get(request.source_lab)
        destination = self.laboratories.get(request.destination_lab)

        if source is None or not source.active:
            request.validation_errors.append("Source laboratory unavailable.")

        if destination is None or not destination.active:
            request.validation_errors.append(
                "Destination laboratory unavailable."
            )

        if destination:
            missing = [
                capability
                for capability in request.required_capabilities
                if capability not in destination.capabilities
            ]
            if missing:
                request.validation_errors.append(
                    f"Missing destination capabilities: {missing}"
                )

        request.status = (
            TransferStatus.VALIDATED
            if not request.validation_errors
            else TransferStatus.REJECTED
        )
        return not request.validation_errors
