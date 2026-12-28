
"""ATLAS Computer Lab Core bootstrap."""

from .config import CoreConfig
from .registry import ModuleRegistry
from .events import EventBus, Event
from .health import HealthMonitor
from .audit import AuditLog
from .workspace import WorkspaceManager


class ATLASCore:
    def __init__(self, config=None):
        self.config = config or CoreConfig()
        self.config.validate()

        self.registry = ModuleRegistry()
        self.events = EventBus()
        self.health = HealthMonitor()
        self.audit = AuditLog()
        self.workspaces = WorkspaceManager()

        self.started = False

    def start(self):
        if self.started:
            return self.health.report()

        self.health.record("configuration", True)
        self.health.record("module_registry", True)
        self.health.record("event_bus", True)
        self.health.record("audit", self.config.audit_enabled)

        self.audit.record(
            "CORE_START",
            "ATLAS",
            f"Version {self.config.version}",
        )

        self.started = True
        self.events.publish(
            Event("core.started", "ATLAS")
        )

        return self.health.report()

    def stop(self):
        if not self.started:
            return False

        self.audit.record("CORE_STOP", "ATLAS")
        self.started = False
        return True


def self_test():
    core = ATLASCore()
    report = core.start()

    assert core.started
    assert report["status"] == "HEALTHY"
    assert core.stop()

    print("bootstrap: OK")
    return True


if __name__ == "__main__":
    self_test()
