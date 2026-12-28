
"""Controls the lifecycle of ATLAS runtime components."""

from enum import Enum
from threading import RLock


class LifecycleState(str, Enum):
    CREATED = "created"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


class Lifecycle:
    def __init__(self):
        self._state = LifecycleState.CREATED
        self._lock = RLock()

    @property
    def state(self):
        with self._lock:
            return self._state

    def transition(self, new_state):
        allowed = {
            LifecycleState.CREATED: {LifecycleState.STARTING},
            LifecycleState.STARTING: {
                LifecycleState.RUNNING, LifecycleState.FAILED
            },
            LifecycleState.RUNNING: {
                LifecycleState.STOPPING, LifecycleState.FAILED
            },
            LifecycleState.STOPPING: {
                LifecycleState.STOPPED, LifecycleState.FAILED
            },
            LifecycleState.STOPPED: set(),
            LifecycleState.FAILED: set(),
        }

        with self._lock:
            if new_state not in allowed[self._state]:
                raise RuntimeError(
                    f"Invalid lifecycle transition: "
                    f"{self._state.value} -> {new_state.value}"
                )
            self._state = new_state
            return self._state
