"""Basic coordination and health checks for the Computer Science Lab."""

from lab_config import DEFAULT_CONFIG
from lab_contracts import ComponentHealth, LabResult
from lab_audit import AuditLedger
from lab_security import AccessController
from lab_sandbox_policy import DEFAULT_SANDBOX_POLICY


class ComputerScienceLab:
    def __init__(self):
        self.config = DEFAULT_CONFIG
        self.audit = AuditLedger()
        self.access = AccessController()
        self.components = {}

    def register_component(self, name, component):
        if not name or not callable(getattr(component, "health_check", None)):
            raise ValueError(
                "Component needs a name and health_check() method."
            )

        if name in self.components:
            raise ValueError("Component is already registered.")

        self.components[name] = component
        self.audit.append("COMPONENT_REGISTERED", {"name": name})

    def health_check(self):
        results = [
            ComponentHealth("configuration", self.config.validate()),
            ComponentHealth("sandbox_policy", DEFAULT_SANDBOX_POLICY.validate()),
            ComponentHealth("audit_ledger", self.audit.verify()),
        ]

        for name, component in self.components.items():
            try:
                healthy = bool(component.health_check())
                results.append(ComponentHealth(name, healthy))
            except Exception as exc:
                results.append(
                    ComponentHealth(name, False, type(exc).__name__)
                )

        return results

    def run_authorized_operation(self, role, operation, function, *args):
        if not self.access.authorize(role, operation):
            self.audit.append(
                "ACCESS_DENIED",
                {"role": role, "operation": operation},
            )
            return LabResult(
                operation, "DENIED", "Permission denied."
            )

        if not callable(function):
            raise TypeError("Operation must be callable.")

        result = function(*args)

        self.audit.append(
            "OPERATION_COMPLETED",
            {"role": role, "operation": operation},
        )

        return LabResult(
            operation,
            "COMPLETED",
            "Operation completed.",
            {"result": result},
        )
