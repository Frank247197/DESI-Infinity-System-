
"""Central runtime coordinator for ATLAS Core."""

from pathlib import Path

from .lifecycle import Lifecycle, LifecycleState
from .permissions import PermissionManager
from .validation import DataValidator
from .serialization import DataSerializer
from .persistence import PersistentStore
from .scheduler import TaskScheduler
from .metrics import RuntimeMetrics
from .diagnostics import RuntimeDiagnostics


class AtlasRuntime:
    def __init__(self, data_directory, workers=4):
        self.lifecycle = Lifecycle()
        self.permissions = PermissionManager()
        self.validator = DataValidator()
        self.serializer = DataSerializer()
        self.store = PersistentStore(Path(data_directory))
        self.scheduler = TaskScheduler(workers)
        self.metrics = RuntimeMetrics()
        self.diagnostics = RuntimeDiagnostics()

    def start(self):
        self.lifecycle.transition(LifecycleState.STARTING)

        try:
            self.diagnostics.record(
                "INFO", "ATLAS runtime started successfully."
            )
            self.lifecycle.transition(LifecycleState.RUNNING)
            return True

        except Exception as error:
            self.lifecycle.transition(LifecycleState.FAILED)
            self.diagnostics.record("CRITICAL", str(error))
            raise

    def require_running(self):
        if self.lifecycle.state != LifecycleState.RUNNING:
            raise RuntimeError("ATLAS runtime is not running.")

    def submit_task(self, function, *args, **kwargs):
        self.require_running()
        self.metrics.increment("tasks_submitted")
        return self.scheduler.submit(function, *args, **kwargs)

    def stop(self):
        if self.lifecycle.state != LifecycleState.RUNNING:
            raise RuntimeError("Only a running runtime can be stopped.")

        self.lifecycle.transition(LifecycleState.STOPPING)

        try:
            self.scheduler.shutdown(wait=True)
            self.diagnostics.record(
                "INFO", "ATLAS runtime stopped successfully."
            )
            self.lifecycle.transition(LifecycleState.STOPPED)

        except Exception as error:
            self.lifecycle.transition(LifecycleState.FAILED)
            self.diagnostics.record("CRITICAL", str(error))
            raise
